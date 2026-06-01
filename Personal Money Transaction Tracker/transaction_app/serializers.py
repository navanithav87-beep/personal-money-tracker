from rest_framework import serializers
from .models import MoneyTransaction


class MoneyTransactionSerializer(serializers.ModelSerializer):

    class Meta:

        model = MoneyTransaction

        fields = '__all__'