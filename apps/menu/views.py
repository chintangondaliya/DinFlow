from django.shortcuts import render

from apps.menu import models


# Create your views here.
def menu(request):
    item_data=models.Menu.objects.all()
    return render(request,'menu.html',{'item_data':item_data})