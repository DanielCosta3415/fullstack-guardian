#!/usr/bin/env python3
"""Run stdlib tests with a workspace-owned temporary root (also works in Codex sandboxes)."""
import argparse, os, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--temp-dir',type=Path,default=Path.cwd()/'work/guardian-test-temp')
    parser.add_argument('--by-module',action='store_true',help='Run each test module in a separate process, preserving failures')
    parser.add_argument('--distribution-remote-signed', action='store_true',
                        help='Opt in to process-only RemoteSigned for the Windows launcher test module')
    args=parser.parse_args()
    temp=args.temp_dir.expanduser().resolve();temp.mkdir(parents=True,exist_ok=True)
    env=os.environ.copy();env['TEMP']=env['TMP']=str(temp);env['PYTHONUTF8']='1'
    env['PATH']=str(Path(sys.executable).parent)+os.pathsep+env.get('PATH','')
    cmd=[sys.executable,'-B','-m','unittest','discover','-s',str(ROOT/'tests'),'-v']
    if args.distribution_remote_signed and not args.by_module:
        parser.error('--distribution-remote-signed requires --by-module')
    if not args.by_module:
        return subprocess.run(cmd,env=env,cwd=ROOT).returncode
    modules=sorted((ROOT/'tests').glob('test_*.py'))
    if not modules:raise ValueError('No test modules found')
    failures=[]
    for module in modules:
        child=env.copy()
        if args.distribution_remote_signed and os.name=='nt' and module.name=='test_distribution_hardening.py':
            child['PSExecutionPolicyPreference']='RemoteSigned'
        print('Module:',module.name,flush=True)
        if subprocess.run([*cmd,'-p',module.name],env=child,cwd=ROOT).returncode:
            failures.append(module.name)
    print('Modules:',len(modules),'Failed:',failures)
    return int(bool(failures))
if __name__=='__main__':sys.exit(main())
