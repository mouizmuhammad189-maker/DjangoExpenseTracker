from ExpenseTracker.models import Expense,Category
from django.shortcuts import render


# Create your views here.
def list_category(request):
    print("list appointments view is called...")

    category = Category.objects.all()

    context = {
        'category': category
    }

    return render(request, "ExpenseTracker/category.html", context=context)



def list_expense(request):
    print("list appointments view is called...")

    expense = Expense.objects.all()

    context = {
        'expense': expense
    }

    return render(request, "ExpenseTracker/expense.html", context=context)

def test_page(request):
    expenses = Expense.objects.all()

    context = {
        'expenses': expenses
    }

    print("test page view is called...")
    return render(request, "ExpenseTracker/tables.html",context=context)
