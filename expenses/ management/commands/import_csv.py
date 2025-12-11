from django.core.management.base import BaseCommand
import pandas as pd
from decimal import Decimal
from expenses.models import Transaction, Account, Category

class Command(BaseCommand):
    help = 'Import CSV z banku do bazy Django'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Ścieżka do pliku CSV')
        parser.add_argument('--default-account', type=str, default='MojeKonto', help='Domyślne konto')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        default_account_name = options['default_account']

        df = pd.read_csv(csv_file)
        df.columns = ['Data', 'Nazwa', 'Wartosc', 'Cos', 'Nazwa_2']

        df['Data'] = pd.to_datetime(df['Data'], format='%d/%m/%Y', errors='coerce').dt.date
        df['Wartosc'] = df['Wartosc'].apply(lambda x: Decimal(str(x).replace('.', '').replace(',', '.')))

        # Pobranie lub utworzenie konta
        account, _ = Account.objects.get_or_create(name=default_account_name)

        # Pobranie istniejących rekordów, żeby nie wklejać duplikatów
        existing_set = set(Transaction.objects.values_list('date', 'description', 'amount'))

        added_count = 0

        for _, row in df.iterrows():
            row_key = (row['Data'], row['Nazwa'], row['Wartosc'])
            if row_key in existing_set:
                continue  # pomijamy duplikat

            # Wykrywanie przelewów wewnętrznych
            desc_lower = row['Nazwa'].lower()
            if "ing" in desc_lower or "poduszka" in desc_lower:
                t_type = "transfer"
                target_account, _ = Account.objects.get_or_create(name="InneKonto")
            else:
                t_type = "expense" if row['Wartosc'] < 0 else "income"
                target_account = None

            # Pobranie kategorii (domyślna)
            category, _ = Category.objects.get_or_create(name="Automatyczna")

            Transaction.objects.create(
                date=row['Data'],
                description=row['Nazwa'],
                amount=abs(row['Wartosc']),
                account=account,
                category=category,
                type=t_type,
                target_account=target_account
            )
            added_count += 1

        self.stdout.write(self.style.SUCCESS(f'Dodano {added_count} nowych rekordów do bazy.'))
