from django.urls import path
from . import views

app_name = 'Sub_cult'

urlpatterns = [
    # =============================================
    # AUTHENTICATION URLS
    # =============================================
    path('auth/student/login/', views.StudentLoginView.as_view(), name='student_login'),
    path('auth/student/signup/', views.StudentSignupView.as_view(), name='student_signup'),
    path('auth/staff/login/', views.StaffLoginView.as_view(), name='staff_login'),
    path('auth/staff/signup/', views.StaffSignupView.as_view(), name='staff_signup'),
    path('auth/logout/', views.LogoutView.as_view(), name='logout'),

    # =============================================
    # DASHBOARD URLS
    # =============================================
    path('dashboard/student/', views.StudentDashboardView.as_view(), name='student_dashboard'),
    path('dashboard/staff/', views.StaffDashboardView.as_view(), name='staff_dashboard'),

    # =============================================
    # EVENT URLS
    # =============================================
    path('events/', views.EventListView.as_view(), name='event_list'),
    path('events/<int:pk>/', views.EventDetailView.as_view(), name='event_detail'),
    path('events/create/', views.EventCreateView.as_view(), name='event_create'),
    path('events/<int:pk>/edit/', views.EventUpdateView.as_view(), name='event_update'),
    path('events/<int:pk>/delete/', views.EventDeleteView.as_view(), name='event_delete'),
    path('events/<int:pk>/registrations/', views.EventRegistrationsView.as_view(), name='event_registrations'),

    # =============================================
    # REGISTRATION URLS
    # =============================================
    path('events/<int:event_id>/register/', views.EventRegisterView.as_view(), name='register_event'),
    path('events/<int:event_id>/unregister/', views.EventUnregisterView.as_view(), name='unregister_event'),

    # =============================================
    # UTILITY URLS
    # =============================================
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('', views.HomeView.as_view(), name='home'),
]