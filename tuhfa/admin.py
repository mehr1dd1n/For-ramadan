from django.contrib import admin
from .models import Region, City, RamadanTime


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ['id', 'name_uz', 'name_ru', 'cities_count']
    search_fields = ['name_uz', 'name_ru']

    def cities_count(self, obj):
        return obj.cities.count()
    cities_count.short_description = "Shaharlar soni"


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['id', 'name_uz', 'region', 'latitude', 'longitude']
    list_filter = ['region']
    search_fields = ['name_uz', 'name_ru']
    list_select_related = ['region']


@admin.register(RamadanTime)
class RamadanTimeAdmin(admin.ModelAdmin):
    list_display = ['id', 'city', 'date', 'day_number', 'fajr', 'sunrise', 'maghrib', 'isha']
    list_filter = ['city__region', 'city', 'date']
    search_fields = ['city__name_uz']
    date_hierarchy = 'date'
    list_select_related = ['city', 'city__region']
    ordering = ['date', 'city']