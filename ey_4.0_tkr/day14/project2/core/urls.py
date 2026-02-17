from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('jd/create/', views.create_jd, name='create_jd'),
    path('jd/<int:jd_id>/upload/', views.upload_resumes, name='upload_resumes'),
    path('jd/<int:jd_id>/results/', views.jd_results, name='jd_results'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
