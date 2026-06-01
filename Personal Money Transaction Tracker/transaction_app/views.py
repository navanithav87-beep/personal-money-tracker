from django.shortcuts import render, redirect, get_object_or_404

from .models import MoneyTransaction
from .forms import TransactionForm

from rest_framework import viewsets
from .serializers import MoneyTransactionSerializer

def transaction_list(request):

    transactions = MoneyTransaction.objects.all()

    return render(
        request,
        'transaction_list.html',
        {
            'transactions': transactions
        }
    )


def add_transaction(request):

    if request.method == 'POST':

        form = TransactionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('transaction_list')

    else:
        form = TransactionForm()

    return render(
        request,
        'transaction_form.html',
        {
            'form': form
        }
    )

def update_transaction(request, id):

    transaction = get_object_or_404(
        MoneyTransaction,
        id=id
    )

    if request.method == 'POST':

        form = TransactionForm(
            request.POST,
            instance=transaction
        )

        if form.is_valid():
            form.save()
            return redirect('transaction_list')

    else:
        form = TransactionForm(instance=transaction)

    return render(
        request,
        'transaction_form.html',
        {
            'form': form,
            'transaction': transaction
        }
    )

def delete_transaction(request, id):

    transaction = get_object_or_404(
        MoneyTransaction,
        id=id
    )

    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')

    return render(
        request,
        'transaction_delete.html',
        {
            'transaction': transaction
        }
    )


# REST API ViewSet
class MoneyTransactionViewSet(viewsets.ModelViewSet):

    queryset = MoneyTransaction.objects.all()

    serializer_class = MoneyTransactionSerializer