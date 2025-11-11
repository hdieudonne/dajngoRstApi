from django.urls import path
from . import views

urlpatterns =[
    path('',views.HelloAuthView.as_view(),name="helloAuth"),
    path('auth/signup/',views.UserCreateView.as_view(),name='signup')
]