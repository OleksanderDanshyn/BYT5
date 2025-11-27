from factory.IDatabase import IDatabase


class SqlServerDatabase(IDatabase):
    def connect(self) -> None:
        print("Connecting to SQL Server database...")

    def execute_query(self, query: str) -> None:
        print(f"Executing query in SQL Server database: {query}")