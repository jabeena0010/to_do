"""
URL configuration for Todo project.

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
from user_app.views import UserRegistrationView,LoginView,LogoutView,BaseView
from task_app.views import *
from api_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usersign/',UserRegistrationView.as_view(),name='signup'),
    path('login/',LoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path("",BaseView.as_view(),name='home'),
    path('add/',AddtaskView.as_view(),name= "add_task"), 
    path('list/',TasklistView.as_view(),name = "list"),
    path('update/<int:pk>',TaskupdateView.as_view(),name='update'),
    path('delete/<int:pk>',Taskdeleteview.as_view(),name='delete'),
    path('complete_task/<int:pk>',TaskcompleteView.as_view(),name="complete"),
    path('search/',Searchview.as_view(),name="search"),
    path('listcreate/',TaskListCreateView.as_view(),name="listcreate"),
    path('retriveupdatedelete/<int:pk>',RetriveUpdateDelete.as_view(),name='rud')
    
]

