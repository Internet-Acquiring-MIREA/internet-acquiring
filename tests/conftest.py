import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.app.core.config import settings


@pytest.fixture
def db_session():
    test_url = settings.database_url.set(database="acquiring_test")

    engine = create_engine(test_url)

    with engine.connect() as connection:
        transaction = connection.begin()
        session = Session(bind=connection)

        try:
            yield session
        finally:
            session.close()
            transaction.rollback()

    engine.dispose()
