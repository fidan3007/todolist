from django.urls import path 
from core.views import *
app_name = 'core'

urlpatterns = [
    path('',index, name='index'),
    path('add/',add, name='add'),
    path('complete/<id>/', complete, name='complete'),
    path('delete/<id>/', delete, name='delete'),
]