from django.urls import path
from .views import auth_view, logout_view

urlpatterns = [
    path('login/', auth_view, name='login'),
    path('register/', auth_view, name='register'),
    path('logout/', logout_view, name='logout'),
]