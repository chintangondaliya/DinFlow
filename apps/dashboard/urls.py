
from django.urls import path
from.import views
app_name = 'dashboard'

urlpatterns = [
     path('',views.dashboard,name='root_home'),
     path('dashboard/',views.dashboard,name='dashboard'),
     path('navbar/',views.navbar,name='navbar'),
]
