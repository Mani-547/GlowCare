from django.contrib import admin

from .models import Service, Booking


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'price',
        'duration',
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'customer_email',
        'phone',
        'service',
        'date',
        'time',
        'status',
        'user',
    )

    search_fields = (
        'name',
        'phone',
        'user__username',
        'user__email',
    )

    list_filter = (
        'service',
        'date',
        'status',
    )

    def customer_email(self, obj):
        if obj.user:
            return obj.user.email
        return '-'

    customer_email.short_description = 'Email'