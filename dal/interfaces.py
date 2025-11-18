from abc import ABC, abstractmethod
from typing import TypeVar, Generic, List


T = TypeVar('T')

class IRepository(ABC, Generic[T]):
    @abstractmethod
    def add(self, entity: T):
        pass

    @abstractmethod
    def remove(self, entity: T):
        pass

    @abstractmethod
    def get_all(self) -> List[T]:
        pass

    @abstractmethod
    def save_changes(self):
        pass