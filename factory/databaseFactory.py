from factory.IDatabase import IDatabase
from factory.databaseType import DatabaseType
from factory.oracleDatabase import OracleDatabase
from factory.sqlServerDatabase import SqlServerDatabase


class DatabaseFactory:
    @staticmethod
    def create_database(database_type: DatabaseType) -> IDatabase:
        if database_type == DatabaseType.SQL_SERVER:
            return SqlServerDatabase()
        elif database_type == DatabaseType.ORACLE:
            return OracleDatabase()
        else:
            raise ValueError("Invalid database type")