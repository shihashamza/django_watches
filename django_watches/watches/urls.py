from django.urls import path, include
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('details',views.details,name='details'),
    path('watches/', views.watches, name='watches'),
] 