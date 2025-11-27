from factory.IDatabase import IDatabase


class OracleDatabase(IDatabase):
    def connect(self) -> None:
        print("Connecting to Oracle database...")

    def execute_query(self, query: str) -> None:
        print(f"Executing query in Oracle database: {query}")