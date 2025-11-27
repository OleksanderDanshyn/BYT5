from typing import List

from adapter.ITarget import ITarget
from adapter.billingSystem import BillingSystem
from adapter.employee import Employee


class EmployeeAdapter(ITarget):
    def __init__(self):
        self.third_party_billing_system = BillingSystem()

    def process_company_salary(self, employees_array: List[List[str]]) -> None:
        employee_list = []
        for row in employees_array:
            employee = Employee(
                int(row[0]),  #id
                row[1],       # name
                row[2],       # designation
                float(row[3]) # salary
            )
            employee_list.append(employee)
        self.third_party_billing_system.process_salary(employee_list)
