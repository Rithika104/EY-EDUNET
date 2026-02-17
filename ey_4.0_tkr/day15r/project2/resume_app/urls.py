from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home, name='home'),
    path('analyzer/', views.analyzer, name='analyzer'),
    path('learning-hub/', views.learning_hub, name='learning_hub'),
    path('learning/<str:skill>/<str:level>/', views.learning_detail, name='learning_detail'),
]

