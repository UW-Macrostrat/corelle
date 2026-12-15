# Changelog

## [Unreleased]

- Run each query on a pooled connection with pre-ping, so a dropped connection no
  longer breaks every later request
- `/api/point` returns `properties.plate_id` again, as the `production` branch did
- Flask 3 and Werkzeug 3; query arguments are read from the URL only
- Allow Python 3.13 and 3.14; upgrade dependencies; cap SQLAlchemy below 2.1
- Repair `uv.lock`, which was written for an unnamed root package
- `import-features --overwrite` replaces the dataset instead of appending to it
- Importing `corelle.engine` no longer reads a `.env` or silences warnings; the server
  does both
- `import-starter-data` works on a fresh database: one plate row per plate ID, and bulk
  inserts in chunks under psycopg's parameter limit
- **Breaking (`corelle.engine`):** rotation, cache and import functions take a SQLAlchemy
  connection as their first argument, so other applications can call them on their own
  database
- Importing `corelle.engine` no longer needs a database: tables are not reflected at
  import, and `CORELLE_DB` is read on first use via `get_database()`
- The server opens one pooled connection per request and closes it at teardown; each CLI
  command runs in one transaction
- Fiona, PyYAML and wget move to the `import` extra, and IPython to `shell`
- `corelle.client` needs geopandas and pandas only for `rotate_dataframe`; they move to
  the `dataframe` extra
- `corelle.engine` no longer requires numba, which it never imported
- `rotate_point` and `rotate_point_with_plate` return `None` for a plate with no rotation
  at the age asked for, as the `production` branch did, instead of raising an error
- `corelle.client` 2.2.0, `corelle.engine` 3.0.2 and `corelle.server` 1.2.0 are
  published to PyPI when their versions change on `main`; wheels no longer ship tests

## [2.2.0] - 2024-01-04

- Update application for Python 3.11
- Update dependencies including SQLAlchemy 2

## [2.0.0]

- Switch dependency management to Poetry
- Break into submodules

## [Unknown]

- New [notebooks](notebooks) showing
  [usage in Python](notebooks/Corelle-Basic-Usage.ipynb) and building towards
  [paleolatitude tracers](notebooks/Corelle-Paleolatitude.ipynb).


## [1.1.0] - 2021-04-16

- Added a `/reconstruct` service that mirrors Macrostrat's legacy endpoint
- Switch dependency management to Poetry

## [1.0.4] - 2020-09-14

- `old_lim` and `young_lim` for plate polygons are now defaulted to the model
  `min_age` and `max_age`.

## [1.0.0] - 2020-08-15

- Created the `@macrostrat/corelle` client-side library.
- Improved Typescript definitions throughout the app.
- First demo of a [client-side application](https://davenquinn.com/viz/corelle-demo-pbdb/)
  using external features.

## [Preliminary] - May 2019 - August 2020

- Initial version of the app
- Conversion to Docker development strategy
