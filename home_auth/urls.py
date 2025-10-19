from django.contrib import admin
from django.urls import path, include
from . views import *

urlpatterns = [
    path('signup/', signup_view, name='sign_up'),
    path('login/', login_view, name='login'),
    path('forgot-password/', forgot_password_view, name='forgot_password'),
    path('reset-password/<str:token>/', reset_password_view, name='reset_password'),
    path('logout/', logout_view, name='logout')
]
