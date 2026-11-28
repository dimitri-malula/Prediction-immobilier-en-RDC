from django.urls import path
from . import views

urlpatterns = [
    path("", views.prediction_prix, name="prediction"),
]