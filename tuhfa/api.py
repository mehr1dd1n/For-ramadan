from rest_framework import viewsets
from .models import Region, City, RamadanTime
from .serializers import RegionSerializer, CitySerializer, RamadanTimeSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone


class RegionViewSet(viewsets.ModelViewSet):

    queryset = Region.objects.all()
    serializer_class = RegionSerializer


class CityViewSet(viewsets.ModelViewSet):

    queryset = City.objects.all()
    serializer_class = CitySerializer

    @action(detail=False, methods=['get'])
    def popular(self, request):

        popular_cities = self.queryset.filter(is_popular=True)
        serializer = self.get_serializer(popular_cities, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def times(self, request, pk=None):

        city = self.get_object()
        times = RamadanTime.objects.filter(city=city).order_by('day')
        serializer = RamadanTimeSerializer(times, many=True)
        return Response({
            'city': city.name,
            'region': city.region.name,
            'times': serializer.data
        })

    @action(detail=True, methods=['get'])
    def today(self, request, pk=None):

        city = self.get_object()
        today = timezone.now().date()
        try:
            time = RamadanTime.objects.get(city=city, date=today)
            serializer = RamadanTimeSerializer(time)
            return Response(serializer.data)
        except RamadanTime.DoesNotExist:
            return Response({'error': 'Bugungi vaqt topilmadi'}, status=404)


class RamadanTimeViewSet(viewsets.ModelViewSet):

    queryset = RamadanTime.objects.all()
    serializer_class = RamadanTimeSerializer

    @action(detail=False, methods=['get'])
    def today(self, request):

        today = timezone.now().date()
        times = self.queryset.filter(date=today).select_related('city__region')

        result = []
        for time in times:
            result.append({
                'city_id': time.city.id,
                'city_name': time.city.name,
                'region_name': time.city.region.name,
                'day': time.day,
                'date': time.date,
                'saharlik': time.saharlik,
                'iftor': time.iftor,
                'is_popular': time.city.is_popular
            })

        return Response({
            'date': today,
            'ramadan_day': times.first().day if times.exists() else None,
            'times': result
        })

    @action(detail=False, methods=['get'])
    def by_date(self, request):
        date_param = request.query_params.get('date')
        if not date_param:
            return Response({'error': 'date parametri kerak'}, status=400)

        from datetime import datetime
        try:
            target_date = datetime.strptime(date_param, '%Y-%m-%d').date()
        except ValueError:
            return Response({'error': 'Noto\'g\'ri format. YYYY-MM-DD bo\'lishi kerak'}, status=400)

        times = self.queryset.filter(date=target_date).select_related('city__region')

        if not times.exists():
            return Response({'error': 'Bu sana uchun ma\'lumot topilmadi'}, status=404)

        result = []
        for time in times:
            result.append({
                'city_id': time.city.id,
                'city_name': time.city.name,
                'region_name': time.city.region.name,
                'day': time.day,
                'saharlik': time.saharlik,
                'iftor': time.iftor,
                'is_popular': time.city.is_popular
            })

        return Response({
            'date': target_date,
            'ramadan_day': times.first().day,
            'times': result
        })