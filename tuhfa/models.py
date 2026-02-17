from django.db import models


class Region(models.Model):
    """O'zbekiston viloyatlari"""
    name = models.CharField(max_length=100, verbose_name="Viloyat nomi")
    name_uz = models.CharField(max_length=100, verbose_name="O'zbekcha nomi")
    name_ru = models.CharField(max_length=100, verbose_name="Ruscha nomi", blank=True)

    class Meta:
        verbose_name = "Viloyat"
        verbose_name_plural = "Viloyatlar"
        ordering = ['name']

    def __str__(self):
        return self.name_uz


class City(models.Model):
    """Shaharlar"""
    region = models.ForeignKey(
        Region,
        on_delete=models.CASCADE,
        related_name='cities',
        verbose_name="Viloyat"
    )
    name = models.CharField(max_length=100, verbose_name="Shahar nomi")
    name_uz = models.CharField(max_length=100, verbose_name="O'zbekcha nomi")
    name_ru = models.CharField(max_length=100, verbose_name="Ruscha nomi", blank=True)
    latitude = models.FloatField(verbose_name="Kenglik (latitude)")
    longitude = models.FloatField(verbose_name="Uzunlik (longitude)")
    timezone = models.CharField(
        max_length=50,
        default='Asia/Tashkent',
        verbose_name="Vaqt mintaqasi"
    )

    class Meta:
        verbose_name = "Shahar"
        verbose_name_plural = "Shaharlar"
        ordering = ['name']

    def __str__(self):
        return f"{self.name_uz} ({self.region.name_uz})"


class RamadanTime(models.Model):
    """Ramazon 2026 saharlilk va iftor vaqtlari"""
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name='ramadan_times',
        verbose_name="Shahar"
    )
    date = models.DateField(verbose_name="Sana")
    day_number = models.PositiveSmallIntegerField(verbose_name="Ramazon kuni")

    # Vaqtlar
    fajr = models.TimeField(verbose_name="Saharlik (Fajr)")
    sunrise = models.TimeField(verbose_name="Quyosh chiqishi")
    dhuhr = models.TimeField(verbose_name="Peshin")
    asr = models.TimeField(verbose_name="Asr")
    maghrib = models.TimeField(verbose_name="Iftor (Mag'rib)")
    isha = models.TimeField(verbose_name="Xufton")

    class Meta:
        verbose_name = "Ramazon vaqti"
        verbose_name_plural = "Ramazon vaqtlari"
        ordering = ['date', 'city']
        unique_together = ['city', 'date']
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['city', 'date']),
        ]

    def __str__(self):
        return f"{self.city.name_uz} - {self.date} (Saharlik: {self.fajr}, Iftor: {self.maghrib})"