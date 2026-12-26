# Existing global native profile validation — 2.4.3

**First decide what you need to prove.** For a list only, run `python tools/test_native_agents.py --global-existing --all --include-packs` without `--run`. Confirm the planned scope and 39 names. If you have only the core installation, use the [29-role project preview](VALIDATION.md) and describe its different scope.

**Before the live command below**, confirm quota, tool access, a fresh evidence directory and that the current checkout matches the installed bytes. A documentation change can change those bytes even if `VERSION` stays the same. Do not use a prior receipt to certify a different checkout.

The default native harness installs a disposable project runtime. Its 39-role
result proves that project installation, not global profile discovery.

After installing this exact reviewed source revision and all ten optional packs globally,
run from a canonical source checkout whose bytes match the shipped archive:

```powershell
python -B tools/test_native_agents.py --diagnose
python -B tools/test_native_agents.py --global-existing --all --include-packs --run --out C:/new-empty-evidence-directory
```

`--run` authorizes account quota consumption for a pilot followed by the campaign.
For supported non-interactive clients an operator may append
`--approvals-reviewer auto-review` explicitly. See [preflight](UPGRADE_240.md).
This mode installs nothing. It
checks `CODEX_HOME` (or the usual user `.codex`), enabled agents, exact version,
ownership receipts, all 39 profile bytes and all shipped runtime source bytes.
It rejects same-name Guardian profiles or agent configuration in project ancestor
directories because native global discovery would be ambiguous. The fixture
project has no locally installed `.codex` profiles or `.guardian` runtime. A00
uses the explicit global router. Children still execute the same real synthetic
fixture checks, under the unchanged workspace-write sandbox and default model.

Global `config.toml` must not contain explicit mappings for any of the 39 Guardian
names: those mappings could override profile discovery. Duplicate Guardian names
under alias filenames in global `agents/` are also rejected. Validation never
removes or rewrites such customizations and never follows a `config_file` target.
Unrelated custom agent profiles and settings are preserved and accepted. Explicit
profile/config TOML reads are bounded to 2 MB each.

Only explicit configuration/policy/receipts, Guardian profiles and runtime hashes
are recorded before and after; root credentials and auth files are never read.
The private hash manifest stays in the evidence directory. A successful summary
must say `runtime_scope: global-existing` and `global_unchanged: true`. It proves
controlled CLI global-role discovery and checks, not general professional
qualification, Desktop/resume behavior, remote attestation or malicious-host
resistance. Do not substitute this result into the release verifier's project
runtime acceptance path, which deliberately requires project-installed files.

Without `--run`, planning consumes no quota and makes no global validation claim.
With global mode, all 39 roles and packs are required; focused retries use the
ordinary isolated project mode and cannot prove a complete global rollout.
