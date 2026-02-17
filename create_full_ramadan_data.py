

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from datetime import date, timedelta, time
from tuhfa.models import Region, City, RamadanTime

REGIONS_DATA = [
    {'name': 'Tashkent',         'name_uz': 'Toshkent viloyati',    'name_ru': 'Ташкентская область'},
    {'name': 'Tashkent City',    'name_uz': 'Toshkent shahri',      'name_ru': 'г. Ташкент'},
    {'name': 'Fergana',          'name_uz': 'Farg\'ona viloyati',   'name_ru': 'Ферганская область'},
    {'name': 'Andijan',          'name_uz': 'Andijon viloyati',     'name_ru': 'Андижанская область'},
    {'name': 'Namangan',         'name_uz': 'Namangan viloyati',    'name_ru': 'Наманганская область'},
    {'name': 'Samarkand',        'name_uz': 'Samarqand viloyati',   'name_ru': 'Самаркандская область'},
    {'name': 'Bukhara',          'name_uz': 'Buxoro viloyati',      'name_ru': 'Бухарская область'},
    {'name': 'Kashkadarya',      'name_uz': 'Qashqadaryo viloyati', 'name_ru': 'Кашкадарьинская область'},
    {'name': 'Surkhandarya',     'name_uz': 'Surxondaryo viloyati', 'name_ru': 'Сурхандарьинская область'},
    {'name': 'Jizzakh',          'name_uz': 'Jizzax viloyati',      'name_ru': 'Джизакская область'},
    {'name': 'Sirdarya',         'name_uz': 'Sirdaryo viloyati',    'name_ru': 'Сырдарьинская область'},
    {'name': 'Navoi',            'name_uz': 'Navoiy viloyati',      'name_ru': 'Навоийская область'},
    {'name': 'Khorezm',          'name_uz': 'Xorazm viloyati',      'name_ru': 'Хорезмская область'},
    {'name': 'Karakalpakstan',   'name_uz': 'Qoraqalpog\'iston',   'name_ru': 'Каракалпакстан'},
]


CITIES_DATA = [
    {
        'region': 'Tashkent',
        'name': 'Tashkent',
        'name_uz': 'Toshkent',
        'name_ru': 'Ташкент',
        'lat': 41.2995,
        'lon': 69.2401,
        'fajr_offset': 0,
        'maghrib_offset': 0,
    },
    {
        'region': 'Tashkent City',
        'name': 'Tashkent City',
        'name_uz': 'Toshkent shahri',
        'name_ru': 'г. Ташкент',
        'lat': 41.2995,
        'lon': 69.2401,
        'fajr_offset': 0,
        'maghrib_offset': 0,
    },
    {
        'region': 'Fergana',
        'name': 'Fergana',
        'name_uz': 'Farg\'ona',
        'name_ru': 'Фергана',
        'lat': 40.3842,
        'lon': 71.7843,
        'fajr_offset': 11,
        'maghrib_offset': 11,
    },
    {
        'region': 'Andijan',
        'name': 'Andijan',
        'name_uz': 'Andijon',
        'name_ru': 'Андижан',
        'lat': 40.7833,
        'lon': 72.3500,
        'fajr_offset': 14,
        'maghrib_offset': 14,
    },
    {
        'region': 'Namangan',
        'name': 'Namangan',
        'name_uz': 'Namangan',
        'name_ru': 'Наманган',
        'lat': 41.0000,
        'lon': 71.6833,
        'fajr_offset': 10,
        'maghrib_offset': 10,
    },
    {
        'region': 'Fergana',
        'name': 'Kokand',
        'name_uz': 'Qo\'qon',
        'name_ru': 'Коканд',
        'lat': 40.5286,
        'lon': 70.9425,
        'fajr_offset': 8,
        'maghrib_offset': 8,
    },
    {
        'region': 'Fergana',
        'name': 'Margilan',
        'name_uz': 'Marg\'ilon',
        'name_ru': 'Маргилан',
        'lat': 40.4714,
        'lon': 71.7253,
        'fajr_offset': 11,
        'maghrib_offset': 11,
    },
    # Samarqand va Buxoro
    {
        'region': 'Samarkand',
        'name': 'Samarkand',
        'name_uz': 'Samarqand',
        'name_ru': 'Самарканд',
        'lat': 39.6542,
        'lon': 66.9597,
        'fajr_offset': -4,
        'maghrib_offset': -4,
    },
    {
        'region': 'Bukhara',
        'name': 'Bukhara',
        'name_uz': 'Buxoro',
        'name_ru': 'Бухара',
        'lat': 39.7681,
        'lon': 64.4556,
        'fajr_offset': -13,
        'maghrib_offset': -13,
    },
    # Qashqadaryo
    {
        'region': 'Kashkadarya',
        'name': 'Shahrisabz',
        'name_uz': 'Shahrisabz',
        'name_ru': 'Шахрисабз',
        'lat': 39.0578,
        'lon': 66.8328,
        'fajr_offset': -5,
        'maghrib_offset': -5,
    },
    # Surxondaryo
    {
        'region': 'Surkhandarya',
        'name': 'Termez',
        'name_uz': 'Termiz',
        'name_ru': 'Термез',
        'lat': 37.2242,
        'lon': 67.2783,
        'fajr_offset': -3,
        'maghrib_offset': -3,
    },
    # Xorazm
    {
        'region': 'Khorezm',
        'name': 'Urgench',
        'name_uz': 'Urganch',
        'name_ru': 'Ургенч',
        'lat': 41.5500,
        'lon': 60.6333,
        'fajr_offset': -24,
        'maghrib_offset': -24,
    },
    {
        'region': 'Khorezm',
        'name': 'Khiva',
        'name_uz': 'Xiva',
        'name_ru': 'Хива',
        'lat': 41.3778,
        'lon': 60.3628,
        'fajr_offset': -25,
        'maghrib_offset': -25,
    },
    # Qoraqalpog'iston
    {
        'region': 'Karakalpakstan',
        'name': 'Nukus',
        'name_uz': 'Nukus',
        'name_ru': 'Нукус',
        'lat': 42.4611,
        'lon': 59.6022,
        'fajr_offset': -28,
        'maghrib_offset': -28,
    },
    # Qolgan viloyat markazlari
    {
        'region': 'Jizzakh',
        'name': 'Jizzakh',
        'name_uz': 'Jizzax',
        'name_ru': 'Джизак',
        'lat': 40.1158,
        'lon': 67.8422,
        'fajr_offset': 2,
        'maghrib_offset': 2,
    },
    {
        'region': 'Sirdarya',
        'name': 'Sirdarya',
        'name_uz': 'Sirdaryo',
        'name_ru': 'Сырдарья',
        'lat': 40.8367,
        'lon': 68.6644,
        'fajr_offset': 3,
        'maghrib_offset': 3,
    },
    {
        'region': 'Navoi',
        'name': 'Navoi',
        'name_uz': 'Navoiy',
        'name_ru': 'Навои',
        'lat': 40.0844,
        'lon': 65.3792,
        'fajr_offset': -9,
        'maghrib_offset': -9,
    },
    {
        'region': 'Kashkadarya',
        'name': 'Karshi',
        'name_uz': 'Qarshi',
        'name_ru': 'Карши',
        'lat': 38.8600,
        'lon': 65.7900,
        'fajr_offset': -7,
        'maghrib_offset': -7,
    },
    {
        'region': 'Surkhandarya',
        'name': 'Denau',
        'name_uz': 'Denov',
        'name_ru': 'Денау',
        'lat': 38.2742,
        'lon': 67.9000,
        'fajr_offset': 0,
        'maghrib_offset': 0,
    },
]

# ============================================================
# TOSHKENT UCHUN ASOSIY VAQTLAR (2026-yil, UzbekistandTime = UTC+5)
# Manba: islami.uz va astronomik hisob asosida
# ============================================================
TASHKENT_BASE_TIMES = [
    # (kun, fajr, sunrise, dhuhr, asr, maghrib, isha)
    # Fevral 18 — Mart 19, 2026
    (1,  '05:55', '07:17', '12:52', '16:15', '18:25', '19:44'),
    (2,  '05:54', '07:16', '12:52', '16:16', '18:26', '19:45'),
    (3,  '05:52', '07:14', '12:52', '16:17', '18:27', '19:46'),
    (4,  '05:51', '07:13', '12:51', '16:18', '18:28', '19:47'),
    (5,  '05:49', '07:11', '12:51', '16:19', '18:30', '19:48'),
    (6,  '05:48', '07:10', '12:51', '16:20', '18:31', '19:49'),
    (7,  '05:46', '07:08', '12:50', '16:22', '18:32', '19:50'),
    (8,  '05:45', '07:07', '12:50', '16:23', '18:33', '19:51'),
    (9,  '05:43', '07:05', '12:50', '16:24', '18:35', '19:52'),
    (10, '05:41', '07:04', '12:49', '16:25', '18:36', '19:54'),
    (11, '05:40', '07:02', '12:49', '16:26', '18:37', '19:55'),
    (12, '05:38', '07:01', '12:49', '16:27', '18:38', '19:56'),
    (13, '05:37', '06:59', '12:48', '16:28', '18:39', '19:57'),
    (14, '05:35', '06:58', '12:48', '16:29', '18:41', '19:58'),
    (15, '05:33', '06:56', '12:48', '16:31', '18:42', '19:59'),
    (16, '05:32', '06:54', '12:47', '16:32', '18:43', '20:01'),
    (17, '05:30', '06:53', '12:47', '16:33', '18:44', '20:02'),
    (18, '05:28', '06:51', '12:46', '16:34', '18:45', '20:03'),
    (19, '05:27', '06:50', '12:46', '16:35', '18:47', '20:04'),
    (20, '05:25', '06:48', '12:46', '16:36', '18:48', '20:05'),
    (21, '05:23', '06:46', '12:45', '16:37', '18:49', '20:06'),
    (22, '05:22', '06:45', '12:45', '16:38', '18:50', '20:08'),
    (23, '05:20', '06:43', '12:44', '16:39', '18:51', '20:09'),
    (24, '05:18', '06:42', '12:44', '16:40', '18:53', '20:10'),
    (25, '05:16', '06:40', '12:44', '16:42', '18:54', '20:11'),
    (26, '05:15', '06:38', '12:43', '16:43', '18:55', '20:12'),
    (27, '05:13', '06:37', '12:43', '16:44', '18:56', '20:14'),
    (28, '05:11', '06:35', '12:42', '16:45', '18:57', '20:15'),
    (29, '05:09', '06:34', '12:42', '16:46', '18:59', '20:16'),
    (30, '05:08', '06:32', '12:41', '16:47', '19:00', '20:17'),
]


def time_add_minutes(t: time, minutes: int) -> time:
    """Vaqtga daqiqa qo'shish (yoki ayirish)"""
    total_minutes = t.hour * 60 + t.minute + minutes
    # Kun chegarasini hisobga olish
    total_minutes = total_minutes % (24 * 60)
    if total_minutes < 0:
        total_minutes += 24 * 60
    return time(total_minutes // 60, total_minutes % 60)


def parse_time(time_str: str) -> time:
    """'HH:MM' formatidan time obyektini olish"""
    h, m = map(int, time_str.split(':'))
    return time(h, m)


def create_regions():
    """Viloyatlarni yaratish"""
    print("📍 Viloyatlar yaratilmoqda...")
    created_count = 0
    for data in REGIONS_DATA:
        region, created = Region.objects.get_or_create(
            name=data['name'],
            defaults={
                'name_uz': data['name_uz'],
                'name_ru': data['name_ru'],
            }
        )
        if created:
            created_count += 1
    print(f"   ✅ {created_count} ta yangi viloyat yaratildi, "
          f"{len(REGIONS_DATA) - created_count} ta allaqachon mavjud.")
    return Region.objects.all()


def create_cities():
    """Shaharlarni yaratish"""
    print("🏙️  Shaharlar yaratilmoqda...")
    created_count = 0
    for data in CITIES_DATA:
        try:
            region = Region.objects.get(name=data['region'])
        except Region.DoesNotExist:
            print(f"   ⚠️  Viloyat topilmadi: {data['region']}")
            continue

        city, created = City.objects.get_or_create(
            name=data['name'],
            region=region,
            defaults={
                'name_uz': data['name_uz'],
                'name_ru': data['name_ru'],
                'latitude': data['lat'],
                'longitude': data['lon'],
                'timezone': 'Asia/Tashkent',
            }
        )
        if created:
            created_count += 1
    print(f"   ✅ {created_count} ta yangi shahar yaratildi, "
          f"{len(CITIES_DATA) - created_count} ta allaqachon mavjud.")
    return City.objects.all()


def create_ramadan_times():
    """Ramazon vaqtlarini hisoblash va bazaga yuklash"""
    print("🌙 Ramazon 2026 vaqtlari hisoblanmoqda...")

    ramadan_start = date(2026, 2, 18)
    cities = City.objects.all().select_related('region')

    # City offsetlarini lug'atga solish
    city_offsets = {data['name']: (data['fajr_offset'], data['maghrib_offset'])
                    for data in CITIES_DATA}

    total_created = 0
    total_skipped = 0

    for city in cities:
        city_name = city.name
        fajr_off, maghrib_off = city_offsets.get(city_name, (0, 0))

        for day_data in TASHKENT_BASE_TIMES:
            day_num, fajr_str, sunrise_str, dhuhr_str, asr_str, maghrib_str, isha_str = day_data
            current_date = ramadan_start + timedelta(days=day_num - 1)

            # Asosiy vaqtlarni parse qilish
            base_fajr    = parse_time(fajr_str)
            base_sunrise = parse_time(sunrise_str)
            base_dhuhr   = parse_time(dhuhr_str)
            base_asr     = parse_time(asr_str)
            base_maghrib = parse_time(maghrib_str)
            base_isha    = parse_time(isha_str)

            # Shahar offsetini qo'shish
            city_fajr    = time_add_minutes(base_fajr,    fajr_off)
            city_sunrise = time_add_minutes(base_sunrise, fajr_off)
            city_dhuhr   = time_add_minutes(base_dhuhr,   fajr_off)
            city_asr     = time_add_minutes(base_asr,     fajr_off)
            city_maghrib = time_add_minutes(base_maghrib, maghrib_off)
            city_isha    = time_add_minutes(base_isha,    maghrib_off)

            obj, created = RamadanTime.objects.get_or_create(
                city=city,
                date=current_date,
                defaults={
                    'day_number': day_num,
                    'fajr':     city_fajr,
                    'sunrise':  city_sunrise,
                    'dhuhr':    city_dhuhr,
                    'asr':      city_asr,
                    'maghrib':  city_maghrib,
                    'isha':     city_isha,
                }
            )
            if created:
                total_created += 1
            else:
                total_skipped += 1

        print(f"   ✅ {city.name_uz} — 30 kunlik ma'lumot yuklandi")

    print(f"\n📊 Jami: {total_created} ta yangi yozuv yaratildi, "
          f"{total_skipped} ta allaqachon mavjud.")


def main():
    print("=" * 60)
    print("  🌙 RAMAZON 2026 MA'LUMOTLARINI YUKLASH")
    print("  O'zbekiston — Barcha viloyatlar va shaharlar")
    print("  Davr: 18-fevral — 19-mart 2026 (30 kun)")
    print("=" * 60)

    # 1. Viloyatlar
    create_regions()

    # 2. Shaharlar
    create_cities()

    # 3. Ramazon vaqtlari
    create_ramadan_times()

    print("\n" + "=" * 60)
    print("✅ Barcha ma'lumotlar muvaffaqiyatli yuklandi!")
    print(f"   Viloyatlar: {Region.objects.count()} ta")
    print(f"   Shaharlar:  {City.objects.count()} ta")
    print(f"   Vaqt yozuvlari: {RamadanTime.objects.count()} ta")
    print("=" * 60)
    print("\n🚀 API endpointlari:")
    print("   http://127.0.0.1:8000/                          — API bosh sahifasi")
    print("   http://127.0.0.1:8000/api/viloyatlar/           — Viloyatlar")
    print("   http://127.0.0.1:8000/api/shaharlar/            — Shaharlar")
    print("   http://127.0.0.1:8000/api/vaqtlar/bugun/        — Bugungi vaqtlar")
    print("   http://127.0.0.1:8000/api/vaqtlar/sana/2026-02-18/ — Sana bo'yicha")
    print("   http://127.0.0.1:8000/api/shaharlar/1/vaqtlar/  — Shahar bo'yicha")


if __name__ == '__main__':
    main()