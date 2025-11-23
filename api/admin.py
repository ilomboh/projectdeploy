from django.contrib import admin
from .models import Event

class EventList(admin.ModelAdmin):
    list_display = ['id', 'event', 'date', 'time', 'location']
    search_fields = ['id', 'event', 'date', 'time']
    list_filter = ['id', 'event', 'date', 'time', 'location']


admin.site.register(Event, EventList)
