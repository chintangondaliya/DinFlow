from django.shortcuts import render

# Create your views here.

from django.contrib.auth.decorators import login_required, user_passes_test

@login_required
@user_passes_test(
    lambda user: user.groups.filter(name="Admin").exists()
)
def dashboard(request):
    return render(request, "dashboard.html")

def navbar(request):
    return render(request,'navbar.html')