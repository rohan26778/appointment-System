from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView
from .views import CustomLoginView
urlpatterns = [
    path('', views.home, name='home_page'),

    # Login routes
    path('admin-login/', views.admin_login_view, name='login_admin'),
    path('user-login/', views.user_login_view, name='login_user'),

    # Dashboards
    path('user-dashboard/', views.user_dashboard_view, name='dashboard_user'),
    path('admin-dashboard/', views.admin_dashboard_view, name='dashboard_admin'),


    # Appointment
    path('create/', views.create_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='view_my_appointments'),

    # Logout
    path('logout/', views.logout_view, name='logout'),


    # Register
    path('user-register/', views.user_register_view, name='register_user'),

    path('admin/view-all-appointments/', views.view_all_appointments, name='view_all_appointments'),

    path('admin/cancel-appointment/', views.cancel_appointment, name='cancel_appointment'),

    path('login/', CustomLoginView.as_view(), name='login'),

    path('admin-dashboard/view-all-appointments/', views.view_all_appointments, name='view_all_appointments'),

    path('admin-dashboard/view-all-appointments/', views.view_all_appointments, name='view_all_appointments'),
    path('admin-dashboard/cancel-appointment/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
]
