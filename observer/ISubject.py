from abc import abstractmethod, ABC

from observer.IObserver import IObserver


class ISubject(ABC):
    @abstractmethod
    def register_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def remove_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def notify_observers(self) -> None:
        pass