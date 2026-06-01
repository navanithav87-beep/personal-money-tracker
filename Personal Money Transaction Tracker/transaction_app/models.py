from django.db import models
from django.contrib.auth.models import User


class TransactionType(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class TransactionCategory(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class MoneyTransaction(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    transaction_type = models.ForeignKey(
        TransactionType,
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        TransactionCategory,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField()

    transaction_date = models.DateField()

    def __str__(self):
        return f"{self.user} - {self.amount}"