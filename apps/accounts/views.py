from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import get_user_model

User = get_user_model()
def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            data = User.objects.get(email=email)
            user = authenticate(request,
                username=data.username,
                password=password
            )
            if user is not None:
                auth_login(request, user)

                if user.groups.filter(name="Admin").exists():
                    return redirect('/dashboard/dashboard/')

                elif user.groups.filter(name="Staff").exists():
                    return redirect("/menu/menu")

                else:
                    return render(request, 'login.html', {
                        'error': 'No role assigned to this account'
                    })

            else:
                return render(request, 'login.html', {
                    'error': 'Invalid password'
                })

        except User.DoesNotExist:
            return render(request, 'login.html', {
                'error': 'Email not registered'
            })

    return render(request, 'login.html')

def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check email already exists
        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already registered'
            })
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        return redirect("login")
    return render(request, 'register.html')


