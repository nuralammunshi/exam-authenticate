from django.shortcuts import render ,redirect
from auth_app.models import *
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib.auth import update_session_auth_hash
# Create your views here.

def registration_form(request):
    if request.method =='POST':
        username =request.POST.get('username')
        email =request.POST.get('email')
        user_type =request.POST.get('user_type')
        password =request.POST.get('password')
        confirmPassword =request.POST.get('confirmPassword')

        if password != confirmPassword:
            messages.error(request, "Passwords do not match.")
            return redirect('registration_form')

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "username already registered.")
            return redirect('registration_form')
        else:
            CustomUser.objects.create_user(
                username=username,
                email=email,
                user_type=user_type,
                password=password,
            )
            messages.success(request, "Account created successfully. Please log in.")
            return redirect('login_form')
    return render(request ,'authenticate/registrationform.html')


def login_form(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.email}!")
            return redirect('home_page')
        else:
            messages.error(request, "Invalid email or password.")
            return redirect('login_form')

    return render(request, 'authenticate/login_form.html')

def logout_user(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login_form')


@login_required
@never_cache
def change_password(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if not request.user.check_password(old_password):
            messages.error(request, "Old password is incorrect.")
            return redirect('change_password')

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return redirect('change_password')

        request.user.set_password(new_password)
        request.user.save()
        update_session_auth_hash(request, request.user)  
        messages.success(request, "Your password has been updated successfully.")
        return redirect('home_page')

    return render(request, 'authenticate/change_password.html')



@never_cache
@login_required
def home_page(request):
    return render(request, 'home_page.html')



     