"""Corelle's database schema, described for `macrostrat.schema_management`."""

from contextlib import contextmanager
from pathlib import Path
from secrets import token_hex

from macrostrat.database import Database
from macrostrat.database.utils import temporary_database
from macrostrat.schema_management import SchemaApp, SchemaDefinition

from .database import get_database

schema_dir = Path(__file__).parent / "schema"


def schema_definition(*, owner=None, depends_on=()) -> SchemaDefinition:
    """The `corelle` schema, as a chunk other applications can add to their own."""
    return SchemaDefinition(
        name="corelle",
        depends_on=list(depends_on),
        provides=[schema_dir],
        owner=owner,
    )


@contextmanager
def planning_database(db):
    """An empty database beside `db`: other Postgres versions print views differently."""
    url = db.engine.url.set(database=f"corelle_plan_{token_hex(4)}")
    with temporary_database(url, exists_ok=False, force_drop=True) as engine:
        plan_db = Database(engine.url)
        try:
            yield plan_db
        finally:
            plan_db.engine.dispose()


def schema_app(db=None) -> SchemaApp:
    """Standalone Corelle's schema, for `db` or the one `CORELLE_DB` names."""
    db = db or get_database()
    return SchemaApp(
        name="corelle",
        database=lambda: db,
        planning_database=lambda: planning_database(db),
        chunks=[schema_definition()],
        # Plans go in the working directory, as the package may be read-only.
        schema_dir=Path.cwd(),
        # Holds only what PostGIS installs.
        excluded_schemas=["public", "topology", "tiger", "tiger_data"],
    )
