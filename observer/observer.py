from observer.IObserver import IObserver
from observer.ISubject import ISubject


class Observer(IObserver):
# Your code goes here... make sure to add this features:
#1. Allow to hold the observer's name (e.g. when user Adam wants to observe the subject)
#2. Creating the Observer
#3. Registering the Observer with the Subject
#4. Removing the Observer from the Subject
#5. Observer will get a notification from the Subject using the following Method
    def __init__(self, user_name: str):
        self.user_name = user_name

    def add_subscriber(self, subject: ISubject) -> None:
        subject.register_observer(self)

    def remove_subscriber(self, subject: ISubject) -> None:
        subject.remove_observer(self)

    def update(self, availability: str) -> None:
        print(f"{self.user_name} received notification: Product is now {availability}")

