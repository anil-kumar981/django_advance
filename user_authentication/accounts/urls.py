from django.urls import path
from .views import dashboard_view, register_view, login_view, logout_view

app_name = 'accounts'


urlpatterns = [
    path('', dashboard_view, name='dashboard'),  # Set login view as the home page
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]