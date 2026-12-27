# Package NIL Displacer with Djinn

The package contains the Matrix controls and contract fixtures, including the
original Displacer attribution.

Use Git, Python 3.9 or later and an x86-64 Linux host. From the project root,
fetch the [pinned Execute kit](https://github.com/exec-software/exec/tree/9b098a2906b07c1103a6d83a22af14e8c53c7604)
once into the user cache. For offline use, set `DJINN_KIT` to the absolute path
of a clean checkout at that revision and skip setup.

```sh
sh scripts/djinn.sh setup
sh scripts/djinn.sh inspect
sh scripts/djinn.sh check
sh scripts/djinn.sh package
```

The launcher verifies the kit before each action. Inspection and validation
scan the checkout. Packaging compares selected files with the Git index,
so stage intentional changes to those files first. Review the selection in
[`djinn.nilf-displacer.nildata`](../djinn.nilf-displacer.nildata). No application code runs during these steps.

Find the local archive at
`.execute/djinn-void/packages/nilf-displacer-v1-rc.1.tar.gz`.
Its top directory is `nilf-displacer-v1-rc.1/`. The command does not publish a release.

## Run project checks

Run these actions separately after provisioning the project dependencies.

- `sh scripts/djinn.sh test` runs `python3 -B tests/test_audit_paths.py`.

## Before distribution

Run the Matrix contract and button display tests with the pinned SDK before
adoption.

See the [packaging decision](adr/0001-djinn-source-package.md).
