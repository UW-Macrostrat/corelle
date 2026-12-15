# Change fragments

Each file here records a pending version change to a Python package. Add one in the pull
request that makes the change:

```bash
uv run mono changeset
```

```markdown
---
corelle.engine: patch
---

- Return `None` for a plate with no rotation at the age asked for
```

Levels are `patch`, `minor` and `major`. `uv run mono version` applies the fragments:
it raises versions, writes each package's `CHANGELOG.md`, refreshes `uv.lock` and deletes
them. Merging that to `main` publishes the packages that moved.
