"""Bounded local diagnostics before a quota-consuming native smoke campaign."""
import json
import hashlib
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile


def environment():
    env = os.environ.copy()
    env['PATH'] = str(Path(sys.executable).parent) + os.pathsep + env.get('PATH', '')
    env.update(PYTHONUNBUFFERED='1', PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
    return env


def _probe(argv, env):
    result = subprocess.run(argv, capture_output=True, text=True, encoding='utf8',
                            errors='replace', timeout=20, env=env)
    if result.returncode:
        raise ValueError('Environment check failed: ' + Path(argv[0]).name)
    return result.stdout.strip()


def diagnose(reviewer=None):
    if reviewer not in (None, 'auto-review'):
        raise ValueError('Unsupported approval reviewer')
    env = environment()
    executable = shutil.which('codex', path=env['PATH'])
    if not executable:
        raise ValueError('Codex CLI unavailable on PATH')
    version = _probe([executable, '--version'], env)
    if not version or (reviewer and '--approvals-reviewer' not in _probe([executable, 'exec', '--help'], env)):
        raise ValueError('Incompatible Codex CLI. Check codex exec --help before using automatic review.')
    interpreter = shutil.which('python', path=env['PATH'])
    if not interpreter:
        raise ValueError('A Python 3.11+ executable named python is required by the native cases')
    _probe([interpreter, '-B', '-c', 'import sys;sys.exit(int(sys.version_info < (3,11)))'], env)
    policy = None
    if os.name == 'nt' and shutil.which('powershell.exe'):
        # A parent pwsh may export its own modules, incompatible with Windows PowerShell.
        native_env = {k:v for k,v in env.items() if k.upper() != 'PSMODULEPATH'}
        try:
            policy = _probe(['powershell.exe','-NoProfile','-Command','Get-ExecutionPolicy'],native_env)
        except (ValueError,OSError,subprocess.TimeoutExpired):
            policy = 'unknown'
    return {'cli':version, 'python':platform.python_version(), 'os':platform.system(),
            'windows_powershell_policy':policy, 'approvals_reviewer':reviewer or 'inherited',
            'sandbox':'workspace-write', 'native_command_verified':False,
            'notice':'Local diagnostic only. No policy change. Use Python directly if PowerShell scripts are restricted.'}


def reviewed_command(command, reviewer):
    if reviewer is None:
        return command
    if reviewer != 'auto-review' or command[1]!='exec' or command[command.index('--sandbox')+1]!='workspace-write':
        raise ValueError('Expected workspace-write with automatic review')
    return [*command[:2], '--approvals-reviewer', reviewer, *command[2:]]


def pilot_passed(events, expected):
    commands = []
    for line in events.splitlines():
        if not line.strip():
            continue
        event = json.loads(line)
        if event.get('type') in ('error','turn.failed'):
            return False
        item = event.get('item') or {}
        if event.get('type') == 'item.completed' and item.get('type') == 'command_execution':
            commands.append(item)
    if len(commands)!=1:
        return False
    cmd = commands[0]
    return (cmd.get('status')=='completed' and type(cmd.get('exit_code')) is int and cmd['exit_code']==0
            and cmd.get('aggregated_output','').strip()==expected
            and re.search(r'''(?:^|[\s'"])python -B check\.py['"]?$''',cmd.get('command','')) is not None)


def snapshot(project):
    result = {}
    for path in project.rglob('*'):
        relative = path.relative_to(project)
        if relative.parts[0] == '.git':
            continue
        if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
            raise ValueError('Unexpected link in pilot project')
        result[str(relative)] = None if path.is_dir() else hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def pilot(command, project, diagnostic):
    """Use a disposable subdirectory of the actual native project. Never change approvals on failure."""
    baseline = snapshot(project)
    with tempfile.TemporaryDirectory(prefix='pilot-',dir=project) as temp:
        folder = Path(temp)
        marker = 'guardian-' + os.urandom(12).hex()
        script = folder/'check.py'
        content = f'import sys\nif sys.version_info < (3,11): sys.exit(2)\nprint({marker!r})\n'.encode()
        script.write_bytes(content)
        prompt = ('Local environment pilot. Run exactly one terminal command python -B check.py '
                  'with the working directory set to ' + folder.as_posix() +
                  '. No other calls, edits, delegation or retries. Return the exit status.')
        result = subprocess.run(command, input=prompt, cwd=project, capture_output=True, timeout=150,
                                text=True, encoding='utf8', errors='replace', env=environment())
        if (result.returncode or script.read_bytes()!=content or not pilot_passed(result.stdout, marker)):
            raise ValueError('ENVIRONMENT_BLOCKED: native pilot not verified. Check authentication, '
                             'quota, Python and non-interactive approvals. If authorized, select '
                             '--approvals-reviewer auto-review. No agent campaign started.')
    if snapshot(project) != baseline:
        raise ValueError('ENVIRONMENT_BLOCKED: project changed during pilot')
    diagnostic['native_command_verified'] = True
