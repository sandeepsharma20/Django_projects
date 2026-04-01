from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name="index"),
    path('delete/<int:id>/',views.delete_task,name="deletetask"),
    path('complete/<int:id>/',views.delete_task,name="completetask"),
]
