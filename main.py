import time

from adapter.employeeAdapter import EmployeeAdapter
from factory.dataAnalyticsEngine import DataAnalyticsEngine
from factory.databaseFactory import DatabaseFactory
from factory.databaseType import DatabaseType
from observer.observer import Observer
from observer.subject import Subject


def db_engines():
    sql_engine = DataAnalyticsEngine(DatabaseFactory.create_database(DatabaseType.SQL_SERVER))
    sql_engine.process_data("Query to process data for SQL Server")
    oracle_engine = DataAnalyticsEngine(DatabaseFactory.create_database(DatabaseType.ORACLE))
    oracle_engine.process_data("Query to process data for Oracle")


def employees_adapter_demo():
    employees_array = [
        ["101", "John", "SE", "10000"],
        ["102", "Smith", "SE", "20000"],
        ["103", "Dev", "SSE", "30000"],
        ["104", "Pam", "SE", "40000"],
        ["105", "Sara", "SSE", "50000"]
    ]
    print("HR system passes employee string array to Adapter\n")
    target = EmployeeAdapter()
    target.process_company_salary(employees_array)


def observing_things():
    red_mi = Subject("Red MI Mobile", 10000, "Out Of Stock")
    user1 = Observer("Anurag")
    user1.add_subscriber(red_mi)
    user2 = Observer("Pranaya")
    user2.add_subscriber(red_mi)
    user3 = Observer("Priyanka")
    user3.add_subscriber(red_mi)
    time.sleep(1)
    print("Red MI Mobile current state : " + red_mi.get_availability())
    print()
    time.sleep(1)
    user3.remove_subscriber(red_mi)
    time.sleep(1)
    red_mi.set_availability("Available")


if __name__ == "__main__":
    db_engines()
    time.sleep(2)
    print()
    employees_adapter_demo()
    time.sleep(2)
    print()
    observing_things()