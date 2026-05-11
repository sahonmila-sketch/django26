from django.urls import path
from .views import koke, koke2, koke3

urlpatterns = [
    path('koke/', koke, name='koke'),
    path('koke2/', koke2, name='koke2'),
    path('koke3/', koke3, name='koke3'),
]