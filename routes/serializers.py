from rest_framework import serializers
from .models import Airport
from .constants import DIRECTION_CHOICES


class AirportSerializer(serializers.ModelSerializer):

    class Meta:
        model = Airport
        fields = '__all__'


class RouteInputSerializer(serializers.Serializer):
    
    start_airport_id = serializers.IntegerField()
    direction = serializers.ChoiceField(choices=DIRECTION_CHOICES)

