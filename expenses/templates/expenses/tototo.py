import csv
from datetime import datetime
from expenses.models import Expense, Category


import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")
django.setup()

with open("expenses/initial_data.csv", newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        # Pobierz lub stwórz kategorię po ID
        cat, _ = Category.objects.get_or_create(
            id=row['category_id'],
            defaults={'name': f"Kategoria {row['category_id']}"}
        )

        # Tworzymy wydatek
        Expense.objects.create(
            date=datetime.strptime(row['date'], "%Y-%m-%d").date(),
            category=cat,
            description=row['description'],
            amount=row['amount'],
            expense_type=row['type']  # np. 'expenses'
        )

