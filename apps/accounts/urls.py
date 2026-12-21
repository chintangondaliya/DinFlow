
from django.urls import path
from.import views


urlpatterns = [
    path('', views.login, name='root_home'),
    path('login/',views.login,name='login'),
    path('register/',views.register,name='register'),
]
