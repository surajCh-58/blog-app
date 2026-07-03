from django.urls import path
from . import views
app_name="Profile"
urlpatterns = [
    path('register',views.RegisterView,name="register"),
    path('login',views.LoginView,name="login"),
    path('logout',views.LogoutView,name="logout"),
    path('',views.DashboardView,name="dashboard"),
    path('update/<int:pk>/',views.RegisterView,name="update")
]
