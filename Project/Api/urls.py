from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('',Home,name='home'),
    path('about/',About,name='about'),
    path('contact/',Contact,name='contact'),
    path('login/',Login,name='login'),
    path('logout/',Logout,name='logout'),
]
