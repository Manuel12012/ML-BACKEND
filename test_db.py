
from sqlalchemy import text
from app.database import engine

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("""
                    SELECT
                        current_database(),
                        current_user,
                        version()
                """)
            )

            database, user, version = result.fetchone()

            print("\n CONEXIÓN EXITOSA A NEON")
            print("----------------------------")
            print(f"Base de datos: {database}")
            print(f"Usuario: {user}")
            print(f"Servidor: {version.split(',')[0]}")

            # Comprobar las tablas existentes
            tables = connection.execute(text("""
                SELECT tablename
                FROM pg_catalog.pg_tables
                WHERE schemaname = 'public'
                ORDER BY tablename
            """)).fetchall()

            print("\n TABLAS ENCONTRADAS:")
            for table in tables:
                print(f" - {table[0]}")

            print(f"\nTotal de tablas: {len(tables)}")

    except Exception as error:
        print("\n ERROR DE CONEXIÓN")
        print(error)

if __name__ == "__main__":
    test_connection()
