import json
import os
from typing import List, Type
from domain.models import Category, Account, Transaction, BaseEntity
from dal.interfaces import IRepository, T


class JsonRepository(IRepository[T]):
    def __init__(self, filename: str, cls_type: Type[T]):

        self.folder_name = "data"


        if not os.path.exists(self.folder_name):
            os.makedirs(self.folder_name)


        self.filepath = os.path.join(self.folder_name, filename)

        self.cls_type = cls_type
        self._items: List[T] = []
        self.load_data()

    def add(self, entity: T):
        self._items.append(entity)
        self.save_changes()

    def remove(self, entity: T):
        self._items.remove(entity)
        self.save_changes()

    def get_all(self) -> List[T]:
        return self._items

    def save_changes(self):

        data = [item.to_dict() for item in self._items]
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load_data(self):

        if not os.path.exists(self.filepath):
            return
        with open(self.filepath, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                self._items = [self.cls_type.from_dict(x) for x in data]
            except json.JSONDecodeError:
                self._items = []




class CategoryRepository(JsonRepository[Category]):
    def __init__(self, filename='categories.json'):
        super().__init__(filename, Category)


class AccountRepository(JsonRepository[Account]):
    def __init__(self, filename='accounts.json'):
        super().__init__(filename, Account)


class TransactionRepository(JsonRepository[Transaction]):
    def __init__(self, filename='transactions.json'):
        super().__init__(filename, Transaction)