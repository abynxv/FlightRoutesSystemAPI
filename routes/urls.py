from django.urls import path
from .views import (
    AirportListCreateView,
    AirportDetailView,
    last_reachable_airport_view,
    longest_duration_airport_view,
    shortest_duration_airport_view
)

urlpatterns = [
    # Airport CRUD endpoints
    path('airports/', AirportListCreateView.as_view(), name='airport-list-create'),
    path('airports/<int:pk>/', AirportDetailView.as_view(), name='airport-detail'),
    
    # Task endpoints
    path('last-reachable/', last_reachable_airport_view, name='last-reachable-airport'),
    path('longest-duration/', longest_duration_airport_view, name='longest-duration-airport'),
    path('shortest-duration/', shortest_duration_airport_view, name='shortest-duration-airport'),
]
