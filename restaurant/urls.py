from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.MenuItemList.as_view(), name='menu-list'),
    path('menu/<int:pk>/', views.MenuItemDetail.as_view(), name='menu-detail'),
    path('bookings/', views.BookingList.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', views.BookingDetail.as_view(), name='booking-detail'),
]
