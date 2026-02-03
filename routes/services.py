from django.db.models import Q
from .models import Airport
from .constants import (
    DIRECTION_LEFT,
    DIRECTION_RIGHT,
    KEY_AIRPORT,
    KEY_DURATION,
    KEY_DIRECTION,
    DEFAULT_MAX_DURATION,
    DEFAULT_MIN_DURATION,
)


class AirportRouteService:

    @staticmethod
    def find_last_reachable_airport(start_airport, direction):

        current = start_airport
        
        while True:
            if direction == DIRECTION_LEFT:
                next_airport = current.left_child
            else:
                next_airport = current.right_child
            
            if not next_airport:
                break
            
            current = next_airport
        
        return current
    
    @staticmethod
    def find_airport_with_longest_duration():

        max_duration = DEFAULT_MAX_DURATION
        result_airport = None
        result_direction = None
        
        for airport in Airport.objects.all():
            if airport.left_duration and airport.left_duration > max_duration:
                max_duration = airport.left_duration
                result_airport = airport
                result_direction = DIRECTION_LEFT
            
            if airport.right_duration and airport.right_duration > max_duration:
                max_duration = airport.right_duration
                result_airport = airport
                result_direction = DIRECTION_RIGHT
        
        return {
            KEY_AIRPORT: result_airport,
            KEY_DURATION: max_duration,
            KEY_DIRECTION: result_direction
        }
    
    @staticmethod
    def find_airport_with_shortest_duration():

        min_duration = DEFAULT_MIN_DURATION
        result_airport = None
        result_direction = None
        
        for airport in Airport.objects.all():
            if airport.left_duration and airport.left_duration < min_duration:
                min_duration = airport.left_duration
                result_airport = airport
                result_direction = DIRECTION_LEFT
            
            if airport.right_duration and airport.right_duration < min_duration:
                min_duration = airport.right_duration
                result_airport = airport
                result_direction = DIRECTION_RIGHT
        
        return {
            KEY_AIRPORT: result_airport,
            KEY_DURATION: min_duration if min_duration != DEFAULT_MIN_DURATION else DEFAULT_MAX_DURATION,
            KEY_DIRECTION: result_direction
        }

