from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world, name='hello'),
    path('test/', views.api_test, name='api_test'),
    path('items/', views.get_items, name='get_items'),
]
