from django.contrib import admin
from . models import *
# Register your models here.


class AdminMedicines(admin.ModelAdmin):
    list_display = ('name', 'price',)
    search_fields = ('name',)
    list_filter = ('price',)

admin.site.register(Medicines , AdminMedicines)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(OrderAnon)
admin.site.register(OrderItemAnon)