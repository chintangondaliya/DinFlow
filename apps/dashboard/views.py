from django.shortcuts import render

# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')

def navbar(request):
    return render(request,'navbar.html')