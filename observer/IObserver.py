from abc import abstractmethod, ABC


class IObserver(ABC):
    @abstractmethod
    def update(self, availability: str) -> None:
        pass