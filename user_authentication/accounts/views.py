from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import UserRegistrationForm, UserLoginForm

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Log the user in after registration
            messages.success(request, "Registration successful!")
            return render(request, 'dashboard.html')
        else:
            return render(request, 'register_form.html', {'form': form})
    return render(request, 'register_form.html', {'form': UserRegistrationForm()})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = authenticate(request, email=email, password=password) # Authenticate using email and password
            if user:
                login(request, user)
                messages.success(request, "Login successful!")
                return render(request, 'dashboard.html', {'user': user})
            else:
                form.add_error(None, "Invalid email or password.")
                return render(request, 'login_form.html', {'form': form})
        else:
            return render(request, 'login_form.html', {'form': form})
    return render(request, 'login_form.html', {'form': UserLoginForm()})

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return render(request, 'login_form.html')

def dashboard_view(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html', {'user': request.user})
    else:
        messages.error(request, "You need to log in to access the dashboard.")
        return render(request, 'login_form.html')