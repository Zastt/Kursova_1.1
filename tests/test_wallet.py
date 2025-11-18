import unittest
import os
from domain.models import TransactionType
from dal.repositories import CategoryRepository, AccountRepository, TransactionRepository
from bll.service import WalletService
from bll.exceptions import InsufficientFundsException


class TestWalletService(unittest.TestCase):

    def setUp(self):

        self.files = ["test_cat.json", "test_acc.json", "test_trans.json"]

        self.cat_repo = CategoryRepository(self.files[0])
        self.acc_repo = AccountRepository(self.files[1])
        self.trans_repo = TransactionRepository(self.files[2])


        self.clear_repos()


        self.service = WalletService(self.cat_repo, self.acc_repo, self.trans_repo) #Zaleznist

    def tearDown(self):
        self.clear_repos()
        for f in self.files:
            if os.path.exists(f):
                os.remove(f)

    def clear_repos(self):

        self.cat_repo._items = []
        self.acc_repo._items = []
        self.trans_repo._items = []

    def test_add_account(self):

        self.service.add_account("Cash", 100.0)
        acc = self.service.get_account_by_name("Cash")
        self.assertIsNotNone(acc)
        self.assertEqual(acc.balance, 100.0)

    def test_expense_decreases_balance(self):
        self.service.add_account("Card", 500)
        self.service.add_transaction("Card", "Food", 100, TransactionType.EXPENSE)
        acc = self.service.get_account_by_name("Card")
        self.assertEqual(acc.balance, 400)

    def test_insufficient_funds_exception(self):
        self.service.add_account("Card", 50)
        with self.assertRaises(InsufficientFundsException):
            self.service.add_transaction("Card", "Luxury", 100, TransactionType.EXPENSE)

    def test_transfer(self):
        self.service.add_account("A", 100)
        self.service.add_account("B", 0)
        self.service.transfer("A", "B", 50)

        acc_a = self.service.get_account_by_name("A")
        acc_b = self.service.get_account_by_name("B")

        self.assertEqual(acc_a.balance, 50)
        self.assertEqual(acc_b.balance, 50)


if __name__ == '__main__':
    unittest.main()