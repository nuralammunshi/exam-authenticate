"""
URL configuration for auth_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from auth_app.views import*
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', registration_form ,name='registration_form'),
    path('login_form/', login_form ,name='login_form'),
    path('logout/', logout_user, name='logout_user'),
    path('home_page/', home_page ,name='home_page'),
    path('change-password/', change_password, name='change_password'),
]
