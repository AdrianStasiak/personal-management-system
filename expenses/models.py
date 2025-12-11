from django.db import models

class Expense(models.Model):
    date = models.DateField()
    category = models.CharField(max_length=50)
    description = models.CharField(max_length=200, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    expense_type = models.CharField(
        max_length=10,
        choices=[('expense','Wydatek'),('income','Przychód')]
    )

    def __str__(self):
        return f"{self.date} - {self.category} - {self.amount} zł"

class Account(models.Model):
    name = models.CharField(max_length=100, unique=True)

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

class Transaction(models.Model):
    date = models.DateField()
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    type = models.CharField(max_length=20)  # expense, income, transfer
    target_account = models.ForeignKey(Account, on_delete=models.SET_NULL, null=True, blank=True, related_name='incoming_transfers')