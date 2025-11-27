from factory.IDatabase import IDatabase


class DataAnalyticsEngine:
    def __init__(self, database: IDatabase):
        self._database = database

    def process_data(self, query: str) -> None:
        self._database.connect()
        self._database.execute_query(query)