from django.urls import path
from .views import min_cars, premium_cars


urlpatterns = [
    path("min", min_cars),
    path("premium", premium_cars)
]