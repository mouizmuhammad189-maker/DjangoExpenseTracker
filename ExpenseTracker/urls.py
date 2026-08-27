from django.urls import path

from ExpenseTracker import views

urlpatterns = [
    path('Category/', views.list_category, name="list_category"),
    path('Expense/', views.list_expense, name="list_expense"),
    path("test_page/", views.test_page, name="test_page"),
]
