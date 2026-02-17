from rest_framework import serializers
from .models import Region, City, RamadanTime


class RegionSerializer(serializers.ModelSerializer):
    cities_count = serializers.SerializerMethodField()

    class Meta:
        model = Region
        fields = ['id', 'name', 'name_uz', 'name_ru', 'cities_count']

    def get_cities_count(self, obj):
        return obj.cities.count()


class CitySerializer(serializers.ModelSerializer):
    region_name = serializers.CharField(source='region.name_uz', read_only=True)

    class Meta:
        model = City
        fields = ['id', 'name', 'name_uz', 'name_ru', 'region', 'region_name',
                  'latitude', 'longitude', 'timezone']


class CityListSerializer(serializers.ModelSerializer):
    """Qisqartirilgan shahar ma'lumotlari (ro'yxat uchun)"""
    region_name = serializers.CharField(source='region.name_uz', read_only=True)

    class Meta:
        model = City
        fields = ['id', 'name_uz', 'region_name']


class RamadanTimeSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name_uz', read_only=True)
    region_name = serializers.CharField(source='city.region.name_uz', read_only=True)

    class Meta:
        model = RamadanTime
        fields = [
            'id', 'city', 'city_name', 'region_name',
            'date', 'day_number',
            'fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'
        ]


class RamadanTimeDetailSerializer(serializers.ModelSerializer):
    """To'liq ma'lumot bilan"""
    city = CitySerializer(read_only=True)

    class Meta:
        model = RamadanTime
        fields = [
            'id', 'city',
            'date', 'day_number',
            'fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'
        ]


class TodayTimesSerializer(serializers.ModelSerializer):
    """Bugungi kun uchun qisqartirilgan ko'rinish"""
    city_name = serializers.CharField(source='city.name_uz', read_only=True)
    region_name = serializers.CharField(source='city.region.name_uz', read_only=True)
    latitude = serializers.FloatField(source='city.latitude', read_only=True)
    longitude = serializers.FloatField(source='city.longitude', read_only=True)

    class Meta:
        model = RamadanTime
        fields = [
            'city_name', 'region_name', 'latitude', 'longitude',
            'date', 'day_number',
            'fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'
        ]