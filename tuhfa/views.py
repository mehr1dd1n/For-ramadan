from datetime import date, datetime
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Region, City, RamadanTime
from .serializers import (
    RegionSerializer,
    CitySerializer,
    CityListSerializer,
    RamadanTimeSerializer,
    RamadanTimeDetailSerializer,
    TodayTimesSerializer,
)


class RegionViewSet(viewsets.ReadOnlyModelViewSet):


    queryset = Region.objects.all().prefetch_related('cities')
    serializer_class = RegionSerializer

    @action(detail=True, methods=['get'], url_path='shaharlar')
    def cities(self, request, pk=None):
        region = self.get_object()
        cities = region.cities.all()
        serializer = CitySerializer(cities, many=True)
        return Response({
            'region': region.name_uz,
            'cities_count': cities.count(),
            'cities': serializer.data
        })


class CityViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = City.objects.all().select_related('region')

    def get_serializer_class(self):
        if self.action == 'list':
            return CityListSerializer
        return CitySerializer

    @action(detail=True, methods=['get'], url_path='vaqtlar')
    def vaqtlar(self, request, pk=None):
        city = self.get_object()
        times = RamadanTime.objects.filter(city=city).order_by('date')
        serializer = RamadanTimeSerializer(times, many=True)
        return Response({
            'city': city.name_uz,
            'region': city.region.name_uz,
            'total_days': times.count(),
            'ramadan_start': '2026-02-18',
            'ramadan_end': '2026-03-19',
            'times': serializer.data
        })

    @action(detail=True, methods=['get'], url_path='bugun')
    def bugun(self, request, pk=None):
        city = self.get_object()
        today = date.today()
        try:
            time_data = RamadanTime.objects.get(city=city, date=today)
            serializer = RamadanTimeDetailSerializer(time_data)
            return Response(serializer.data)
        except RamadanTime.DoesNotExist:
            return Response(
                {
                    'message': f"Bugun ({today}) Ramazon vaqtlari topilmadi. "
                               f"Ramazon 2026: 18-fevral - 19-mart 2026"
                },
                status=status.HTTP_404_NOT_FOUND
            )


class RamadanTimeViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = RamadanTime.objects.all().select_related('city', 'city__region')
    serializer_class = RamadanTimeSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        # Filter parametrlar
        city_id = self.request.query_params.get('shahar')
        date_param = self.request.query_params.get('sana')
        region_id = self.request.query_params.get('viloyat')
        city_name = self.request.query_params.get('shahar_nomi')

        if city_id:
            queryset = queryset.filter(city_id=city_id)
        if date_param:
            queryset = queryset.filter(date=date_param)
        if region_id:
            queryset = queryset.filter(city__region_id=region_id)
        if city_name:
            queryset = queryset.filter(city__name_uz__icontains=city_name)

        return queryset

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return RamadanTimeDetailSerializer
        return RamadanTimeSerializer

    @action(detail=False, methods=['get'], url_path='bugun')
    def bugun(self, request):

        today = date.today()
        queryset = self.get_queryset().filter(date=today).order_by(
            'city__region__name', 'city__name'
        )

        region_id = request.query_params.get('viloyat')
        if region_id:
            queryset = queryset.filter(city__region_id=region_id)

        if not queryset.exists():
            return Response({
                'sana': str(today),
                'message': f"Bugun ({today}) Ramazon 2026 tarkibiga kirmaydi. "
                           f"Ramazon 2026 muddati: 18-fevral — 19-mart 2026.",
                'ramazon_boshlanish': '2026-02-18',
                'ramazon_tugash': '2026-03-19',
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = TodayTimesSerializer(queryset, many=True)
        return Response({
            'sana': str(today),
            'jami_shaharlar': queryset.count(),
            'vaqtlar': serializer.data
        })

    @action(detail=False, methods=['get'], url_path='sana/(?P<target_date>[0-9]{4}-[0-9]{2}-[0-9]{2})')
    def sana(self, request, target_date=None):

        try:
            parsed_date = datetime.strptime(target_date, '%Y-%m-%d').date()
        except ValueError:
            return Response(
                {'error': 'Noto\'g\'ri sana formati. To\'g\'ri format: YYYY-MM-DD (masalan: 2026-02-18)'},
                status=status.HTTP_400_BAD_REQUEST
            )

        queryset = RamadanTime.objects.filter(
            date=parsed_date
        ).select_related('city', 'city__region').order_by(
            'city__region__name', 'city__name'
        )

        region_id = request.query_params.get('viloyat')
        if region_id:
            queryset = queryset.filter(city__region_id=region_id)

        city_id = request.query_params.get('shahar')
        if city_id:
            queryset = queryset.filter(city_id=city_id)

        if not queryset.exists():
            return Response({
                'sana': target_date,
                'message': f"Ushbu sana ({target_date}) uchun ma'lumot topilmadi. "
                           f"Ramazon 2026 muddati: 18-fevral — 19-mart 2026.",
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = TodayTimesSerializer(queryset, many=True)
        day_num = queryset.first().day_number if queryset.exists() else None

        return Response({
            'sana': target_date,
            'ramazon_kuni': day_num,
            'jami_shaharlar': queryset.count(),
            'vaqtlar': serializer.data
        })