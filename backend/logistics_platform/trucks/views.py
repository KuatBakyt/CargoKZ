from rest_framework import viewsets, filters
from .models import Truck
from .serializers import TruckSerializer

class TruckViewSet(viewsets.ModelViewSet):
    queryset = Truck.objects.all()
    serializer_class = TruckSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['city', 'type']
