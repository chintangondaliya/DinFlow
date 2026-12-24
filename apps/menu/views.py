from django.shortcuts import render

from apps.menu import models


# Create your views here.
from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
@user_passes_test(
    lambda user: user.groups.filter(name="Staff").exists()
)
def menu(request):
    item_data=models.Menu.objects.all()
    return render(request,'menu.html',{'item_data':item_data})