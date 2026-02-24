from django.urls import path
from .views import DashboardStatsAggregateAPIView, DashboardStatsDetailAPIView, DashboardStatsWeekAPIView

urlpatterns = [
    path('stats/week/', DashboardStatsWeekAPIView.as_view(), name='dashboard-stats-week'),
    path('stats/aggregate/', DashboardStatsAggregateAPIView.as_view(), name='dashboard-stats-aggregate'),
    path('stats/detail/', DashboardStatsDetailAPIView.as_view(), name='dashboard-stats-detail'),
]
