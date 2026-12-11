from sqlalchemy import inspect, text


def test_database_schema(db_session):
    inspector = inspect(db_session.connection())
    tables = set(inspector.get_table_names())

    expected = {
        "merchants",
        "transactions",
        "refunds",
        "alembic_version",
    }

    assert expected.issubset(tables)


def test_database_revision(db_session):
    revision = db_session.execute(
        text("SELECT version_num FROM alembic_version")
    ).scalar_one()

    assert revision == "47ce0248c3c1"


def test_refunds_foreign_key(db_session):
    inspector = inspect(db_session.connection())
    foreign_keys = inspector.get_foreign_keys("refunds")

    assert any(
        fk["referred_table"] == "transactions"
        and fk["constrained_columns"] == ["transaction_id"]
        for fk in foreign_keys
    )
