from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('submit-reading/', views.submit_reading, name='submit_reading'),
    path('requests/', views.request_list, name='request_list'),
    path('requests/new/', views.new_request, name='new_request'),
    path('requests/<str:request_id>/', views.request_detail, name='request_detail'),
]

