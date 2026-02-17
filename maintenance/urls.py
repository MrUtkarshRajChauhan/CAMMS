from django.urls import path
from . import views

urlpatterns = [
    path('', views.maintenance_list, name='maintenance_list'),
    path('create/', views.create_request, name='create_request'),
    path('update/<int:pk>/', views.update_request, name='update_request'),
    path('delete/<int:pk>/', views.delete_request, name='delete_request'),
]