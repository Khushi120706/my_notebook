from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('new/', views.new_note, name='new'),
    path('note/<int:pk>/', views.note_detail, name='note'),
    path('delete/<int:pk>/', views.delete_note, name='delete'),
    path('search/', views.search_page, name='search'),
]