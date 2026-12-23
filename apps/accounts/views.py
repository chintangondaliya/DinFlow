from django.contrib.auth.models import User
from django.shortcuts import render, redirect

from apps.accounts.models import Register


# Create your views here.
def login(request):
    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            data = Register.objects.get(email=email)
            if data.password == password:
                return redirect('/dashboard/dashboard')
            else:
                return render(request, 'login.html', {
                    'error': 'Invalid password'
                })
        except Register.DoesNotExist:
            return render(request, 'login.html', {
                'error': 'Email not registered'
            })
    return render(request, 'login.html')

def register(request):
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')

        registration = Register.objects.create(name=name, email=email, password=password)
        return redirect("login")

    return render(request,'register.html')



