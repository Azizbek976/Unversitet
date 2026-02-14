"""
URL configuration for core project.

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

from main.views import home_page, fanlar_view, fanlar_delete_view, fanlar_delete_confirm_view, yonalish_view, \
    yonalish_delete_confirm_view, yonalish_delete_view, ustozlar_view, ustoz_delete_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('' , home_page),
    path('fanlar/' , fanlar_view),
    path('fanlar/<int:id>/delete/' , fanlar_delete_view),
    path('fanlar/<int:id>/delete/confirm/' , fanlar_delete_confirm_view),
    path('yonalishlar/' , yonalish_view),
    path('yonalishlar/<int:id>/delete/confirm/' , yonalish_delete_confirm_view),
    path('yonalishlar/<int:id>/delete/' , yonalish_delete_view),
    path('ustozlar/' , ustozlar_view),
    path('ustozlar/<int:id>/delete/' , ustoz_delete_view)


]



































