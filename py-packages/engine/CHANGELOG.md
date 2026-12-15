# Changelog

## [3.0.2] - 2026-12-15

- `rotate_point` and `rotate_point_with_plate` return `None` for a plate with no rotation
  at the age asked for, instead of raising an error

## [3.0.1] - 2026-12-15

- No longer requires numba, which it never imported

## [3.0.0] - 2026-11-14

- **Breaking:** rotation, cache and import functions take a SQLAlchemy connection as
  their first argument, so other applications can call them on their own database
- Importing the package no longer needs a database: tables are not reflected at import,
  and `CORELLE_DB` is read on first use via `get_database()`
- Importing the package no longer reads a `.env` or silences warnings
- Each CLI command runs in one transaction
- `import-features --overwrite` replaces the dataset instead of appending to it
- `import-starter-data` works on a fresh database: one plate row per plate ID, and bulk
  inserts in chunks under psycopg's parameter limit
- Fiona, PyYAML and wget move to the `import` extra, and IPython to `shell`
- Allow Python 3.13 and 3.14; cap SQLAlchemy below 2.1
