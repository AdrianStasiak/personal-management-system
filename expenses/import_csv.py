import os
import django
import csv
from datetime import datetime
from decimal import Decimal

# 1️⃣ Ustawienie Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
django.setup()

# 2️⃣ Import modeli
from expenses.models import Transaction, Category, Account

# 3️⃣ Ścieżka do CSV względem tego pliku
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "initial_data.csv")

# 4️⃣ Wczytanie CSV i import do bazy
with open(csv_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        try:
            # 4a. Pobranie lub stworzenie kategorii
            cat, _ = Category.objects.get_or_create(
                id=int(row['category_id']),
                defaults={'name': f"Kategoria {row['category_id']}"}
            )

            # 4b. Pobranie konta – zakładamy, że account_id istnieje w bazie
            acc = Account.objects.get(id=int(row['account_id']))

            # 4c. Pobranie target_account, jeśli istnieje (np. przy transferach)
            target_acc = None
            if row.get('target_account_id'):
                try:
                    target_acc = Account.objects.get(id=int(row['target_account_id']))
                except Account.DoesNotExist:
                    target_acc = None

            # 4d. Kwota – oczyszczenie i konwersja na Decimal
            raw_amount = row['amount'].strip().replace('"', '')
            amount = Decimal(raw_amount)

            # 4e. Tworzenie transakcji
            transaction = Transaction.objects.create(
                date=datetime.strptime(row['date'], "%Y-%m-%d").date(),
                description=row['description'],
                amount=amount,
                account=acc,
                category=cat,
                type=row['type'],
                target_account=target_acc
            )

            # 4f. Log
            print(f"Dodano transakcję: {transaction.description} | {transaction.amount} | {transaction.date}")

        except Exception as e:
            print(f"Błąd przy wierszu {row}: {e}")
