from django.contrib import admin
from .models import Client, Measurement, Order

admin.site.register(Client)
admin.site.register(Measurement)
admin.site.register(Order)