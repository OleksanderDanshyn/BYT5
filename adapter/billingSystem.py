from typing import List

from adapter.employee import Employee


class BillingSystem:
    def process_salary(self, list_employee: List[Employee]) -> None:
        for employee in list_employee:
            print(f"Rs.{employee.salary} Salary Credited to {employee.name} Account")