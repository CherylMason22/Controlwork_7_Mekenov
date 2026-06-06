from django.contrib import admin
from webapp.models import GuestbookEntry

@admin.register(GuestbookEntry)
class GuestbookEntryAdmin(admin.ModelAdmin):
    list_display = ('id', 'author_name', 'author_email', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('author_name', 'author_email')