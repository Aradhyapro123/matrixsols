from django.contrib import admin

# Register your models here.
# orders/admin.py
from django.contrib import admin
from .models import TopupOrder

@admin.register(TopupOrder)
class TopupOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'game_uid', 'amount', 'payment_utr', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('game_uid', 'payment_utr')
    actions = ['mark_processing', 'mark_completed']

    def mark_processing(self, request, queryset):
        updated = queryset.update(status='PROCESSING')
        self.message_user(request, f"{updated} order(s) marked as Processing.")
    mark_processing.short_description = "Mark selected orders as Processing"

    def mark_completed(self, request, queryset):
        updated = queryset.update(status='COMPLETED')
        self.message_user(request, f"{updated} order(s) marked as Completed.")
    mark_completed.short_description = "Mark selected orders as Completed"
