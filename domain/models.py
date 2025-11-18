import uuid
from datetime import datetime
from enum import Enum
from abc import ABC


class TransactionType(Enum):
    INCOME = "Income"
    EXPENSE = "Expense"


#                        ------------------- Тут йде наслідуваня бАазове------------------------!!!!
class BaseEntity(ABC):
    def __init__(self):
        self._id = str(uuid.uuid4())

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        self._id = value

    # --------------------------------Поліморфізм коен спадкоємиць має містить to_dict------!!!!!!
    def to_dict(self):
        raise NotImplementedError("Subclasses must implement to_dict")


#                                     _______________Спадкоємці __________________!!!!!
class Category(BaseEntity):
    def __init__(self, name: str):
        super().__init__()
        self._name = name

    @property
    def name(self): return self._name

    @name.setter
    def name(self, value):
        if not value: raise ValueError("Category name cannot be empty")
        self._name = value

    def to_dict(self):
        return {"id": self.id, "name": self._name}

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["name"])
        obj.id = data["id"]
        return obj


class Account(BaseEntity):
    def __init__(self, name: str, balance: float = 0.0):
        super().__init__()
        self._name = name
        self._balance = balance

    @property
    def name(self): return self._name

    @property
    def balance(self): return self._balance

    def adjust_balance(self, amount: float):
        self._balance += amount

    def to_dict(self):
        return {"id": self.id, "name": self._name, "balance": self._balance}

    @classmethod
    def from_dict(cls, data):
        obj = cls(data["name"], data["balance"])
        obj.id = data["id"]
        return obj


class Transaction(BaseEntity):
    def __init__(self, account_id: str, category_name: str, amount: float, t_type: TransactionType,
                 date: datetime = None):
        super().__init__()
        self._account_id = account_id
        self._category_name = category_name
        self._amount = amount
        self._type = t_type
        self._date = date if date else datetime.now()

    @property
    def date(self): return self._date

    @property
    def amount(self): return self._amount

    @property
    def type(self): return self._type

    @property
    def category_name(self): return self._category_name

    @property
    def account_id(self): return self._account_id

    def to_dict(self):
        return {
            "id": self.id,
            "account_id": self._account_id,
            "category_name": self._category_name,
            "amount": self._amount,
            "type": self._type.value,
            "date": self._date.isoformat()
        }

    @classmethod
    def from_dict(cls, data):
        obj = cls(
            data["account_id"],
            data["category_name"],
            data["amount"],
            TransactionType(data["type"]),
            datetime.fromisoformat(data["date"])
        )
        obj.id = data["id"]
        return obj