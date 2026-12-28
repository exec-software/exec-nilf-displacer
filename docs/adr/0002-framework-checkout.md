# ADR 0002 — Fetch pinned NIL Framework source units in package CI

Status — Proposed

## Context

The package workflow builds its own SDK from the commit in
`framework-revision.txt`. Recent framework revisions keep the compiler,
standard library and other source units in Git submodules. A plain parent
checkout leaves their directories empty and configuration fails before the
Displacer tests run.

## Decision

Request recursive submodules on the framework checkout only. Use the
commits recorded in the parent tree. Before installing build dependencies,
check the parent revision, recursive submodule status and essential compiler
and library inputs. Accept older framework revisions that supply these files
directly. Keep the SDK pin and Displacer's Matrix package manifest unchanged.

## Tradeoffs

A split framework checkout downloads additional repositories. If a pinned
unit is missing or points at another commit, the job stops before the SDK
build. The check verifies the source layout. The locked package and display
tests still verify the behavior of the resulting SDK.

## Verification

Run the checkout check against the current package pin from the Displacer
root. Use a fresh directory outside the package.

```sh
framework="$(mktemp -d)"
git clone https://github.com/exec-software/exec-nilf.git "$framework"
git -C "$framework" checkout --detach "$(cat framework-revision.txt)"
git -C "$framework" submodule update --init --recursive
python3 -B tests/check_framework.py "$framework"
```

With a split framework pin, the check should reject the initial checkout
before initialization and succeed afterward. Run both
[consumer tests](../../readme.md#compatibility-and-tests) with the built SDK.
