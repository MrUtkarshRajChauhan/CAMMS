from django.contrib import admin
from .models import Building, Room, Asset, AssetDetail

admin.site.register(Building)
admin.site.register(Room)
admin.site.register(AssetDetail)

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'asset_type', 'room', 'operational_status')
    search_fields = ('name', 'room__room_number')
    list_filter = ('asset_type', 'operational_status')