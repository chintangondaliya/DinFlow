from django.contrib import admin
from django.urls import path
from.import views
import apps.menu

urlpatterns = [
    path(" ",views.menu, name="root_home"),
    path('menu/',views.menu, name="menu")


]