# Guardian in one working session

[Project home in Portuguese](../README.md) · [Architecture](ARCHITECTURE_EVOLUTION.md) · [Operations](PLATFORM_ENGINEERING.md) · [Support](../SUPPORT.md)

Guardian helps a Codex user turn a request into scoped work with checks and a review trail. For example, when an API field changes, ask who consumes it, what might break and which test would show the break. The primary thread decides whether direct work is enough. It can call available specialists when independent perspectives matter.

## Try a local preview

Open a reviewed source checkout or extracted release at the directory containing `install.py`. Use Python 3.11 or later and Git. Substitute `python3` for `python` where appropriate. No model call is needed for these examples.

```sh
python --version
python tools/guardian.py validate
python tools/guardian.py route --project . --prompt "Review an API field change without editing files"
python tools/test_native_agents.py --all --include-packs
```

Look for a successful validation, read the suggested mode and risk, then inspect the planned role names. The last command lists 39 profiles. Omit `--include-packs` to see the 29 core profiles. A preview cannot demonstrate that a profile is installed or that a model completed the task.

## Install in one existing project

Replace `../my-project` with a real directory other than this checkout. Run the first command alone, review the planned operation and stop if there is a conflict.

```sh
python install.py --project "../my-project"
```

If you approve that destination, apply and check the result.

```sh
python install.py --project "../my-project" --apply
python install.py --project "../my-project" --doctor
```

The project receives a local runtime in `.guardian/`, account-style configuration under `.codex/`, skills under `.agents/skills/` and an instruction block in `AGENTS.md`. Review changes before sharing them. For account scope use `--user` instead of the project option throughout. Keep the ownership receipt and backups. To preview removal, use the original scope with `--uninstall` and omit `--apply`.

## Check the result in Codex

Read any warnings from the doctor. Open a fresh conversation in the configured project with a compatible authenticated client. Ask “Trace one API request to its validation and identify the test that covers invalid input. Report what you could not verify.” Inspect the paths and actual test result. For formal native runs, review the [global validation procedure](GLOBAL-NATIVE-VALIDATION.md) first. Live runs consume account quota.

## Explore the implementation

The optional Portuguese diagrams trace [installation](atlas/instalacao.html) and [routing](atlas/roteamento.html). Open the local HTML files in a browser. The [English architecture map](ARCHITECTURE_EVOLUTION.md) explains the boundaries in text.

## Where to go next

- [Catalog](CATALOG.md) and [coordination](COORDINATION_RUNTIME.md) explain who produces a result and how it is checked.
- [Security](../SECURITY.md) covers untrusted inputs. [Continuity](CONTINUATION.md) explains how to resume a bounded task.
- [Release acceptance](RELEASE_ACCEPTANCE.md) separates a local test from approval to publish. [Evidence by revision](COMPLETION-STATUS.md) separates historical records from current checks.
