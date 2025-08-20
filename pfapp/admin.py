from django.contrib import admin
from .models import User


class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'date_joined')  # Add or modify fields here
    search_fields = ('username', 'email')  # Allow search by username and email
    list_filter = ('date_joined',)  # Add filters by date
    ordering = ('-date_joined',)  # Order by date_joined in descending order

    fields = ('username', 'email', 'password', 'date_joined')  # Add all the fields you want
    readonly_fields = ('date_joined',)  # Make certain fields read-only if desired

admin.site.register(User, UserAdmin)

