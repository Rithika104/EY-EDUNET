from django.urls import path
from .views import message_api

urlpatterns = [
    path('messages/', message_api),
]
