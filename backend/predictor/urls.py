"""URL routes for the predictor app."""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/health/", views.index, name="health"),
    path("predict", views.handle_prediction, name="predict"),
    path("predict/", views.handle_prediction, name="predict-slash"),
    path("api/predict/", views.handle_prediction, name="api-predict"),
]
