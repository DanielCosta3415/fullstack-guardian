# What can you check in one Guardian session?

[Home in Portuguese](../README.md) · [Reading paths](GUIA.md) · [Support](../SUPPORT.md)

Suppose you rename a field in an API response. Your tests pass. Will yesterday’s mobile app still work?

Guardian helps you ask Codex to trace the field to its consumers, find a test that would catch a break and tell you what remains unknown. The main conversation decides when it can answer directly and when an independent specialist would help.

## Try a local preview

Open a reviewed checkout or extract the release ZIP. Start in the folder containing `install.py`. Have Git and Python 3.11 or later available. Substitute `python3` for `python` if needed.

```sh
python --version
python tools/guardian.py validate
```

Look for `"ok": true`. If validation fails, resolve the first error before installing. If it passes, try these two local commands.

```sh
python tools/guardian.py route --project . --prompt "Review an API field change without editing files"
python tools/test_native_agents.py --all --include-packs
```

The first suggests a mode, risk and reviewers for the current folder. The second lists 39 planned profiles. Drop `--include-packs` to see just the 29 core profiles.

**Did any specialist run?** No. Both commands work without calling a model. The preview can list a profile even if your client hasn’t loaded it.

## Install in one existing project

Replace `../my-project` with an existing folder outside this checkout. Start with a simulation.

```sh
python install.py --project "../my-project"
```

Check the destination and proposed changes. Stop if you see a conflict. Want this for your whole account? Start over with `--user` in place of the project option and keep that scope for every step.

If you approve the project changes, apply them.

```sh
python install.py --project "../my-project" --apply
```

Now check the same folder.

```sh
python install.py --project "../my-project" --doctor
```

Read the warnings. Look for the runtime in `.guardian/`, configuration in `.codex/`, skills in `.agents/skills/` and instructions in `AGENTS.md`. Review what you intend to share. Keep the ownership receipt and backups. To preview removal, use the original scope with `--uninstall` and omit `--apply`.

## Check the result in Codex

Open a fresh conversation in that project using a compatible, authenticated client. Try this request.

> Trace one API field from the response to a consumer. Find a test using the old field name. Show the paths you checked and tell me what you couldn’t verify.

Open the cited test. Does it actually exercise an old client? If it checks only the new response, you still have an open question. Ask for a compatibility test before you rely on the change.

Live native runs consume account quota. Review the [global procedure](GLOBAL-NATIVE-VALIDATION.md) before choosing one.

## Where to go next

The following guides are primarily in Portuguese.

- **How does it work?** Open the local [installation](atlas/instalacao.html) and [routing](atlas/roteamento.html) diagrams in a browser or read the [architecture overview](ARCHITECTURE_EVOLUTION.md).
- **Who checks the result?** Look up a [role](CATALOG.md), then follow the [review process](COORDINATION_RUNTIME.md).
- **What should I keep private?** Check the [security guidelines](../SECURITY.md) before you [save progress](CONTINUATION.md).
- **Can we publish?** Compare the [release criteria](RELEASE_ACCEPTANCE.md) with the [evidence for that revision](COMPLETION-STATUS.md).
