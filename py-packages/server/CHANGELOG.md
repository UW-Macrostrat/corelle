# Changelog

## [1.3.0] - 2026-12-15 [_changes_](https://github.com/UW-Macrostrat/corelle/compare/corelle.server-v1.2.0...corelle.server-v1.3.0)

- Require Python 3.11
- Require `corelle.client` 2.3.0 or newer.
- Require `corelle.engine` 3.1.0 or newer.

## [1.2.0] - 2026-12-15

- First version published to PyPI
- Each request uses one pooled connection with pre-ping, closed at teardown, so a dropped
  connection no longer breaks every later request
- `/api/point` returns `properties.plate_id` again, as the `production` branch did
- Flask 3 and Werkzeug 3; query arguments are read from the URL only
- The server, not `corelle.engine`, reads a `.env` and silences warnings
- Allow Python 3.13 and 3.14
