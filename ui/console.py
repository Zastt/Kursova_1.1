import sys
from domain.models import TransactionType
from dal.repositories import CategoryRepository, AccountRepository, TransactionRepository
from bll.service import WalletService
from bll.exceptions import WalletException


def print_menu():
    print("\n===----------- ГАМАНЕЦЬ -----------===")
    print("1. Додати категорію")
    print("2. Список категорій")
    print("3. Створити рахунок")
    print("4. Стан рахунків")
    print("5. Додати Дохід")
    print("6. Додати Витрату")
    print("7. Переказ між рахунками")
    print("8. Пошук транзакцій")
    print("0. Вихід")


def get_float(prompt):

    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Будь ласка, введіть коректне число (наприклад: 100 або 50.5).")


def start_app():

    cat_repo = CategoryRepository()
    acc_repo = AccountRepository()
    trans_repo = TransactionRepository()

    #  робить залежності
    service = WalletService(cat_repo, acc_repo, trans_repo)

    while True:
        print_menu()
        choice = input("Оберіть опцію: ")

        try:
            if choice == '1':
                name = input("Назва нової категорії: ")
                service.add_category(name)
                print(" Категорію додано.")

            elif choice == '2':
                print("\n--- Категорії ---")
                categories = service.get_categories()
                if not categories:
                    print("Список порожній.")
                for c in categories:
                    print(f"- {c.name}")

            elif choice == '3':
                name = input("Назва рахунку: ")
                bal = get_float("Початковий баланс: ")
                service.add_account(name, bal)
                print(" Рахунок створено.")

            elif choice == '4':
                print("\n--- Рахунки ---")
                accounts = service.get_accounts()
                if not accounts:
                    print("Рахунків ще немає.")
                for a in accounts:
                    print(f"{a.name}: {a.balance:.2f} грн")

            elif choice == '5':
                acc = input("На який рахунок: ")
                cat = input("Категорія доходу: ")
                amt = get_float("Сума: ")
                service.add_transaction(acc, cat, amt, TransactionType.INCOME)
                print(" Дохід зараховано.")

            elif choice == '6':
                acc = input("З якого рахунку: ")
                cat = input("Категорія витрати: ")
                amt = get_float("Сума: ")
                service.add_transaction(acc, cat, amt, TransactionType.EXPENSE)
                print(" Витрату списано.")

            elif choice == '7':
                src = input("Звідки (назва рахунку): ")
                dst = input("Куди (назва рахунку): ")
                amt = get_float("Сума переказу: ")
                service.transfer(src, dst, amt)
                print(" Переказ успішний.")

            elif choice == '8':
                query = input("Пошук (категорія або сума): ")
                results = service.search_transactions(query)
                print(f"\nЗнайдено записів: {len(results)}")
                for t in results:
                    # показує дату категорію і суму
                    print(f"{t.date.strftime('%Y-%m-%d')} | {t.category_name} | {t.amount:.2f} ({t.type.value})")

            elif choice == '0':
                print("До побачення!")
                sys.exit()

            else:
                print("Невідома команда. Спробуйте ще раз.")

        except WalletException as e:
            # превірка на помилки хвата чи не хвата грошей
            print(f" Помилка: {e}")
        except Exception as e:
            # перевірка на помилки технічні
            print(f" Критична помилка: {e}")