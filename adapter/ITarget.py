from abc import ABC, abstractmethod
from typing import List


class ITarget(ABC):
    @abstractmethod
    def process_company_salary(self, employees_array: List[List[str]]) -> None:
        pass