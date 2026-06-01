from django.contrib import admin
from .models import TransactionType, TransactionCategory, MoneyTransaction

admin.site.register(TransactionType)
admin.site.register(TransactionCategory)
admin.site.register(MoneyTransaction)