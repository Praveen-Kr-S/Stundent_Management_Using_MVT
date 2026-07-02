from django.urls import path,include
from .views import *

urlpatterns = [
    path("",Home,name="home"),#Read the students information from db
    path("add/",Add,name="add"),#Add new student information to db
]