
# Route directions
DIRECTION_LEFT = 'left'
DIRECTION_RIGHT = 'right'

# Direction choices for serializers
DIRECTION_CHOICES = [
    (DIRECTION_LEFT, 'Left'),
    (DIRECTION_RIGHT, 'Right'),
]

# Response keys
KEY_AIRPORT = 'airport'
KEY_DURATION = 'duration'
KEY_DIRECTION = 'direction'
KEY_ERROR = 'error'
KEY_MESSAGE = 'message'

# Error messages
ERROR_AIRPORT_NOT_FOUND = 'Airport not found'
ERROR_NO_AIRPORTS_WITH_DURATIONS = 'No airports with durations found'

# Default values
DEFAULT_MAX_DURATION = 0
DEFAULT_MIN_DURATION = float('inf')
