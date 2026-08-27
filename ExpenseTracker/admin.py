from django.contrib import admin

from ExpenseTracker.models import Expense,Category


# Register your models here.
@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('id','category','amount','description','created_at','updated_at','date')
    list_filter = ('category','date')
    search_fields = ('category','description')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name','created_at','updated_at',)
    list_filter = ('name',)
    search_fields = ('name',    )

