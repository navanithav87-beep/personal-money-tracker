from django.urls import path
from . import views  # This import is valid here

urlpatterns = [
    path('', views.transaction_list, name='transaction_list'),
    path('add/', views.add_transaction, name='transaction_add'),
    path('edit/<int:id>/', views.update_transaction, name='transaction_edit'),
    path('delete/<int:id>/', views.delete_transaction, name='transaction_delete'),
]
