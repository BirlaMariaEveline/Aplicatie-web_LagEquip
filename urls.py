from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog, name='catalog'),
    path('rezerva/<int:echipament_id>/', views.rezerva, name='rezerva'),
    path('rezervari/', views.rezervari, name='rezervari'),

    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('confirm-email/<int:user_id>/', views.confirm_email, name='confirm_email'),

    path('regulament/', views.regulament, name='regulament'),
]