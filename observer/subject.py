from typing import List

from observer.IObserver import IObserver
from observer.ISubject import ISubject

#The ConcreteSubject class
#The Subject have states and notifies all observers when the state changes.
class Subject(ISubject):
    def __init__(self, product_name: str, product_price: int, availability: str):
        self.observers: List[IObserver] = []
        self.product_name = product_name
        self.product_price = product_price
        self.availability = availability

    def get_availability(self) -> str:
        return self.availability

    def set_availability(self, availability: str) -> None:
        self.availability = availability
        print("Availability changed from Out of Stock to Available.")
        self.notify_observers()

    def register_observer(self, observer: IObserver) -> None:
        print(f"Observer Added : {observer.user_name}")
        self.observers.append(observer)

    def remove_observer(self, observer: IObserver) -> None:
        print(f"Observer Removed : {observer.user_name}")
        self.observers.remove(observer)

    def notify_observers(self) -> None:
        print(
            f"Product Name :{self.product_name}, product Price : {self.product_price} is Now available. So, notifying all Registered users ")
        print()
        for observer in self.observers:
            observer.update(self.availability)
