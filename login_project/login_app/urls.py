from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.LoginTemplateView.as_view(), name='login-template'),
    path('api/login/', views.LoginView.as_view(), name='api-login'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('api/logout/', views.LogoutView.as_view(), name='api-logout'),
    path('api/user/', views.UserDetailView.as_view(), name='user-detail'),
]
