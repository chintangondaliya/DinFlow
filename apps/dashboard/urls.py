
from django.urls import path
from.import views


urlpatterns = [
     path('',views.home,name='root_home'),
     path('home/',views.home,name='home'),
]
