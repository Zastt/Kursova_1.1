from domain.models import Category, Account, Transaction, TransactionType
from dal.repositories import CategoryRepository, AccountRepository, TransactionRepository
from bll.exceptions import WalletException, InsufficientFundsException, EntityNotFoundException


class WalletService:
    def __init__(self, cat_repo: CategoryRepository, acc_repo: AccountRepository, trans_repo: TransactionRepository):

        self.cat_repo = cat_repo
        self.acc_repo = acc_repo
        self.trans_repo = trans_repo


    def add_category(self, name):
        categories = self.cat_repo.get_all()
        if any(c.name == name for c in categories):
            raise WalletException(f"Категорія '{name}' вже існує.")
        self.cat_repo.add(Category(name))

    def get_categories(self):
        return self.cat_repo.get_all()


    def add_account(self, name, initial_balance=0.0):
        accounts = self.acc_repo.get_all()
        if any(a.name == name for a in accounts):
            raise WalletException(f"Рахунок '{name}' вже існує.")
        self.acc_repo.add(Account(name, initial_balance))

    def get_accounts(self):
        return self.acc_repo.get_all()

    def get_account_by_name(self, name):
        accounts = self.acc_repo.get_all()
        acc = next((a for a in accounts if a.name == name), None)
        if not acc:
            raise EntityNotFoundException(f"Рахунок '{name}' не знайдено.")
        return acc


    def add_transaction(self, account_name, category_name, amount, t_type: TransactionType):
        try:
            account = self.get_account_by_name(account_name)
        except EntityNotFoundException:
            raise WalletException(f"Рахунок '{account_name}' не існує.")

        if amount <= 0:
            raise WalletException("Сума має бути більше нуля.")

        if t_type == TransactionType.EXPENSE:
            if account.balance < amount:
                raise InsufficientFundsException("Недостатньо коштів.")
            account.adjust_balance(-amount)
        else:
            account.adjust_balance(amount)


        self.acc_repo.save_changes()


        categories = self.cat_repo.get_all()
        if not any(c.name == category_name for c in categories):
            self.add_category(category_name)

        trans = Transaction(account.id, category_name, amount, t_type)
        self.trans_repo.add(trans)

    def transfer(self, from_acc_name, to_acc_name, amount):
        if amount <= 0: raise WalletException("Сума переказу має бути позитивною.")

        src = self.get_account_by_name(from_acc_name)
        dst = self.get_account_by_name(to_acc_name)

        if src.balance < amount:
            raise InsufficientFundsException("Недостатньо коштів для переказу.")

        src.adjust_balance(-amount)
        dst.adjust_balance(amount)

        self.acc_repo.save_changes()

        t1 = Transaction(src.id, "Переказ (Вихід)", amount, TransactionType.EXPENSE)
        t2 = Transaction(dst.id, "Переказ (Вхід)", amount, TransactionType.INCOME)

        self.trans_repo.add(t1)
        self.trans_repo.add(t2)

    def search_transactions(self, keyword):
        res = []
        for t in self.trans_repo.get_all():
            if keyword.lower() in t.category_name.lower() or keyword == str(t.amount):
                res.append(t)
        return res