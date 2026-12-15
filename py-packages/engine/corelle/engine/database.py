from functools import cache
from os import environ

from macrostrat.database import Database


def database_url():
    return environ.get("CORELLE_DB", "postgresql:///plate-rotations")


def get_database(url=None) -> Database:
    """The database for the CLI and the server; engine functions take a connection."""
    return _database(url or database_url())


@cache
def _database(url):
    # Pre-ping replaces pooled connections the server has dropped.
    return Database(url, pool_pre_ping=True)


def initialize(db=None, drop=False):
    """Create the schema, or what is missing from it."""
    # Imported here as the toolkit is slow to load, and servers don't need it.
    from .schema_app import schema_app

    db = db or get_database()
    if drop:
        db.run_sql("DROP SCHEMA IF EXISTS corelle CASCADE", raise_errors=True)
    schema_app(db).provision()
