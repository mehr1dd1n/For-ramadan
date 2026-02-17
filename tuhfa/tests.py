from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from datetime import date
from .models import Region, City, RamadanTime


class RegionAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.region = Region.objects.create(
            name='Tashkent',
            name_uz='Toshkent viloyati',
            name_ru='Ташкентская область'
        )

    def test_region_list(self):
        response = self.client.get('/api/viloyatlar/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_region_detail(self):
        response = self.client.get(f'/api/viloyatlar/{self.region.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name_uz'], 'Toshkent viloyati')


class CityAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.region = Region.objects.create(
            name='Tashkent', name_uz='Toshkent viloyati', name_ru=''
        )
        self.city = City.objects.create(
            region=self.region,
            name='Tashkent',
            name_uz='Toshkent',
            name_ru='Ташкент',
            latitude=41.2995,
            longitude=69.2401,
        )

    def test_city_list(self):
        response = self.client.get('/api/shaharlar/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_city_detail(self):
        response = self.client.get(f'/api/shaharlar/{self.city.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class RamadanTimeAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.region = Region.objects.create(
            name='Tashkent', name_uz='Toshkent', name_ru=''
        )
        self.city = City.objects.create(
            region=self.region,
            name='Tashkent', name_uz='Toshkent', name_ru='',
            latitude=41.2995, longitude=69.2401,
        )
        from datetime import time
        self.rtime = RamadanTime.objects.create(
            city=self.city,
            date=date(2026, 2, 18),
            day_number=1,
            fajr=time(5, 55),
            sunrise=time(7, 17),
            dhuhr=time(12, 52),
            asr=time(16, 15),
            maghrib=time(18, 25),
            isha=time(19, 44),
        )

    def test_ramadan_times_list(self):
        response = self.client.get('/api/vaqtlar/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_filter_by_date(self):
        response = self.client.get('/api/vaqtlar/?sana=2026-02-18')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_filter_by_city(self):
        response = self.client.get(f'/api/vaqtlar/?shahar={self.city.id}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_city_vaqtlar(self):
        response = self.client.get(f'/api/shaharlar/{self.city.id}/vaqtlar/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_sana_endpoint(self):
        response = self.client.get('/api/vaqtlar/sana/2026-02-18/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['sana'], '2026-02-18')

    def test_invalid_date(self):
        response = self.client.get('/api/vaqtlar/sana/noto-gri-sana/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)