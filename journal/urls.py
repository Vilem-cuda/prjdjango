from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('trades/', views.trade_list, name='trade_list'),
    path('trades/<int:pk>/', views.trade_detail, name='trade_detail'),
    path('trades/add/', views.add_trade, name='add_trade'),
    path('trades/<int:pk>/edit/', views.edit_trade, name='edit_trade'),
]