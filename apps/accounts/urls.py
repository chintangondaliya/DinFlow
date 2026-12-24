
from django.urls import path
from.import views


urlpatterns = [
    path('', views.user_login, name='root_home'),
    path('login/',views.user_login,name='login'),
    path('register/',views.register,name='register'),
]
