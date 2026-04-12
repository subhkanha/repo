from django.urls import path
from . import views

urlpatterns = (
    # Frontend Pages
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # REST API Endpoints (CRUD)
    path('api/users/', views.api_user_list_create, name='api_list'),
    path('api/users/<int:pk>/', views.api_user_detail, name='api_detail'),
)