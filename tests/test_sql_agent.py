from sqlalchemy import text

from database.postgres import get_engine


def test_database_connection():

    engine = get_engine()

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT version();")
        )

        print("\nConnected Successfully ✅\n")

        for row in result:
            print(row[0])


if __name__ == "__main__":
    test_database_connection()