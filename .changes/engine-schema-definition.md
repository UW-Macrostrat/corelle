---
corelle.engine: minor
---

- The schema is managed with `macrostrat.schema_management`: `corelle schema` plans, applies
  and syncs changes, and `corelle init` builds through it
- `corelle.engine.schema_app.schema_definition()` gives the schema as a chunk that other
  applications can add to theirs
- Add a unique index on `corelle.plate_polygon (id, plate_id, model_id)`
