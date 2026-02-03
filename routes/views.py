from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Airport
from .serializers import AirportSerializer, RouteInputSerializer
from .services import AirportRouteService
from .constants import (
    KEY_ERROR,
    KEY_MESSAGE,
    KEY_AIRPORT,
    KEY_DURATION,
    KEY_DIRECTION,
    ERROR_AIRPORT_NOT_FOUND,
    ERROR_NO_AIRPORTS_WITH_DURATIONS,
)


class AirportListCreateView(APIView):
    
    def get(self, request):
        airports = Airport.objects.all()
        serializer = AirportSerializer(airports, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = AirportSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AirportDetailView(APIView):
    
    def get(self, request, pk):
        airport = get_object_or_404(Airport, pk=pk)
        serializer = AirportSerializer(airport)
        return Response(serializer.data)
    
    def put(self, request, pk):
        airport = get_object_or_404(Airport, pk=pk)
        serializer = AirportSerializer(airport, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        airport = get_object_or_404(Airport, pk=pk)
        serializer = AirportSerializer(airport, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        airport = get_object_or_404(Airport, pk=pk)
        airport.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
def last_reachable_airport_view(request):
    serializer = RouteInputSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    start_airport_id = serializer.validated_data['start_airport_id']
    direction = serializer.validated_data['direction']
    
    try:
        start_airport = Airport.objects.get(id=start_airport_id)
    except Airport.DoesNotExist:
        return Response({KEY_ERROR: ERROR_AIRPORT_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    
    result_airport = AirportRouteService.find_last_reachable_airport(start_airport, direction)
    serializer = AirportSerializer(result_airport)
    return Response(serializer.data)


@api_view(['GET'])
def longest_duration_airport_view(request):
    result = AirportRouteService.find_airport_with_longest_duration()
    
    if not result[KEY_AIRPORT]:
        return Response({KEY_MESSAGE: ERROR_NO_AIRPORTS_WITH_DURATIONS}, status=status.HTTP_404_NOT_FOUND)
    
    return Response({
        KEY_AIRPORT: AirportSerializer(result[KEY_AIRPORT]).data,
        KEY_DURATION: result[KEY_DURATION],
        KEY_DIRECTION: result[KEY_DIRECTION]
    })


@api_view(['GET'])
def shortest_duration_airport_view(request):
    result = AirportRouteService.find_airport_with_shortest_duration()
    
    if not result[KEY_AIRPORT]:
        return Response({KEY_MESSAGE: ERROR_NO_AIRPORTS_WITH_DURATIONS}, status=status.HTTP_404_NOT_FOUND)
    
    return Response({
        KEY_AIRPORT: AirportSerializer(result[KEY_AIRPORT]).data,
        KEY_DURATION: result[KEY_DURATION],
        KEY_DIRECTION: result[KEY_DIRECTION]
    })
