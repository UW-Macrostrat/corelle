from click.testing import CliRunner
from corelle.engine import cli
from corelle.engine.database import get_database, initialize
from corelle.engine.schema_app import schema_app, schema_definition
from macrostrat.database import Database
from macrostrat.database.utils import temporary_database
from macrostrat.schema_management import build_schema
from pytest import fixture
from sqlalchemy import text

FUNCTIONS = """
SELECT p.oid::regprocedure::text FROM pg_proc p
WHERE p.pronamespace = 'corelle'::regnamespace
"""


@fixture
def empty_db():
    url = get_database().engine.url.set(database="corelle_schema_test")
    with temporary_database(url, ensure_empty=True, force_drop=True) as engine:
        db = Database(engine.url)
        yield db
        db.engine.dispose()


def test_every_function_is_created(empty_db):
    """Failed statements are skipped, not raised, so look for what they create."""
    build_schema(empty_db, [schema_definition()])
    with empty_db.engine.connect() as conn:
        functions = set(conn.execute(text(FUNCTIONS)).scalars())
    names = {f.removeprefix("corelle.").split("(")[0] for f in functions}
    assert names == {
        "build_proj_string",
        "cart2sph",
        "degrees",
        "euler_to_quaternion",
        "invert_rotation",
        "quaternion_multiply",
        "quaternion_to_euler",
        "radians",
        "rotate_geometry",
        "rotate_geometry_pointwise",
        "rotate_point",
        "rotate_vector",
        "sph2cart",
    }


def test_plan_is_empty_after_initialize(empty_db):
    initialize(empty_db)
    assert schema_app(empty_db).plan() == []


def test_plan_restores_a_missing_index(empty_db):
    initialize(empty_db)
    empty_db.run_sql("DROP INDEX corelle.plate_polygon_unique_idx", raise_errors=True)
    (statement,) = schema_app(empty_db).plan()
    assert "plate_polygon_unique_idx" in statement


def test_initialize_keeps_data_unless_dropping(empty_db):
    initialize(empty_db)
    empty_db.run_sql(
        "INSERT INTO corelle.model (name) VALUES ('test')", raise_errors=True
    )

    def count_models():
        with empty_db.engine.connect() as conn:
            return conn.execute(text("SELECT count(*) FROM corelle.model")).scalar()

    initialize(empty_db)
    assert count_models() == 1
    initialize(empty_db, drop=True)
    assert count_models() == 0


def test_schema_commands_are_available():
    result = CliRunner().invoke(cli, ["schema", "graph"])
    assert result.exit_code == 0, result.output
    assert "corelle" in result.output


def test_schema_definition_takes_owner_and_dependencies():
    chunk = schema_definition(owner="macrostrat", depends_on=["public"])
    assert chunk.owner == "macrostrat"
    assert chunk.depends_on == ["public"]
