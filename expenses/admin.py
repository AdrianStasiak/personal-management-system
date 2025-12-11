from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Expense
from .models import Transaction, Account, Category

admin.site.register(Expense)
admin.site.register(Transaction)
admin.site.register(Account)
admin.site.register(Category)