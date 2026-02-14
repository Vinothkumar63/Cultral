from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
from django.http import HttpResponseForbidden
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme

from .models import User, College, StudentProfile, StaffProfile, Event, Registration
from .forms import LoginForm, StudentSignupForm, StaffSignupForm, EventForm


# =====================================================
# AUTHENTICATION VIEWS
# =====================================================

class StudentLoginView(View):
    """Handle student login"""
    template_name = 'registration/student_login.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('Sub_cult:student_dashboard')
        form = LoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.get_user()
            if user and user.is_student():
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                # Respect 'next' parameter if present
                next_url = request.GET.get('next') or request.POST.get('next')
                if next_url and next_url.startswith('/'):
                    return redirect(next_url)
                return redirect('Sub_cult:student_dashboard')
            else:
                messages.error(request, "Invalid credentials or not a student account")
        return render(request, self.template_name, {'form': form})


class StaffLoginView(View):
    """Handle staff login"""
    template_name = 'registration/staff_login.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('Sub_cult:staff_dashboard')
        form = LoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.get_user()
            if user and user.is_staff_member():
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                next_url = request.GET.get('next') or request.POST.get('next')
                if next_url and next_url.startswith('/'):
                    return redirect(next_url)
                return redirect('Sub_cult:staff_dashboard')
            else:
                messages.error(request, "Invalid credentials or not a staff account")
        return render(request, self.template_name, {'form': form})


class StudentSignupView(View):
    """Handle student registration"""
    template_name = 'registration/student_signup.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('Sub_cult:student_dashboard')
        form = StudentSignupForm()
        colleges = list(College.objects.values_list('name', flat=True))
        return render(request, self.template_name, {'form': form, 'colleges': colleges})

    def post(self, request):
        form = StudentSignupForm(request.POST)
        colleges = list(College.objects.values_list('name', flat=True))
        if form.is_valid():
            # Create or choose college: enforce a single-college policy
            college_name = form.cleaned_data.get('college', '').strip()
            if College.objects.exists():
                college = College.objects.first()
            else:
                college, _ = College.objects.get_or_create(name=college_name or 'Default College')

            # Create user
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data.get('first_name', ''),
                last_name=form.cleaned_data.get('last_name', ''),
                role='student'
            )
            
            # Create student profile
            StudentProfile.objects.create(
                user=user,
                college=college,
                register_no=form.cleaned_data['register_no']
            )
            
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('Sub_cult:student_login')
        return render(request, self.template_name, {'form': form, 'colleges': colleges})


class StaffSignupView(View):
    """Handle staff registration"""
    template_name = 'registration/staff_signup.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('Sub_cult:staff_dashboard')
        form = StaffSignupForm()
        colleges = list(College.objects.values_list('name', flat=True))
        return render(request, self.template_name, {'form': form, 'colleges': colleges})

    def post(self, request):
        form = StaffSignupForm(request.POST)
        colleges = list(College.objects.values_list('name', flat=True))
        # Prevent multiple staff accounts (defensive check)
        if StaffProfile.objects.exists():
            messages.error(request, "A staff account already exists. Contact the administrator.")
            return redirect('Sub_cult:staff_login')

        if form.is_valid():
            # Create or choose college: enforce single-college policy
            college_name = form.cleaned_data.get('college', '').strip()
            if College.objects.exists():
                college = College.objects.first()
            else:
                college, _ = College.objects.get_or_create(name=college_name or 'Default College')

            # Create user
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data.get('first_name', ''),
                last_name=form.cleaned_data.get('last_name', ''),
                role='staff'
            )
            
            # Create staff profile
            StaffProfile.objects.create(
                user=user,
                college=college
            )
            
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('Sub_cult:staff_login')
        return render(request, self.template_name, {'form': form, 'colleges': colleges})


class LogoutView(View):
    """Handle user logout"""
    def get(self, request):
        logout(request)
        messages.success(request, "Logged out successfully!")
        return redirect('Sub_cult:home')


# =====================================================
# MIXIN CLASSES FOR ACCESS CONTROL
# =====================================================

class StudentRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Ensure user is a student"""
    def test_func(self):
        return self.request.user.is_student()

    def handle_no_permission(self):
        messages.error(self.request, "You must be logged in as a student to access this page.")
        login_url = reverse('Sub_cult:student_login')
        next_url = self.request.get_full_path()
        return redirect(f"{login_url}?next={next_url}")


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Ensure user is staff"""
    def test_func(self):
        return self.request.user.is_staff_member()

    def handle_no_permission(self):
        messages.error(self.request, "You must be logged in as staff to access this page.")
        login_url = reverse('Sub_cult:staff_login')
        next_url = self.request.get_full_path()
        return redirect(f"{login_url}?next={next_url}")


# =====================================================
# STUDENT VIEWS
# =====================================================

class StudentDashboardView(StudentRequiredMixin, TemplateView):
    """Student dashboard with statistics"""
    template_name = 'student/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            student_profile = StudentProfile.objects.get(user=self.request.user)
        except StudentProfile.DoesNotExist:
            return context
        
        # Get registered events
        registrations = Registration.objects.filter(student=student_profile).select_related('event')
        registered_events = [reg.event for reg in registrations]
        
        # Get upcoming events
        today = timezone.now().date()
        upcoming_events = Event.objects.filter(
            date__gte=today
        ).exclude(
            id__in=[event.id for event in registered_events]
        ).select_related('created_by__user')
        
        context.update({
            'student_profile': student_profile,
            'registered_events': registrations,
            'registered_events_count': len(registrations),
            'available_events': upcoming_events,
            'upcoming_events_count': upcoming_events.count(),
        })
        return context


# =====================================================
# STAFF VIEWS
# =====================================================

class StaffDashboardView(StaffRequiredMixin, TemplateView):
    """Staff dashboard with statistics"""
    template_name = 'staff/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            staff_profile = StaffProfile.objects.get(user=self.request.user)
        except StaffProfile.DoesNotExist:
            return context
        
        # Get staff's events
        events = Event.objects.filter(created_by=staff_profile)
        
        # Get statistics
        total_registrations = Registration.objects.filter(event__created_by=staff_profile).count()
        today = timezone.now().date()
        upcoming = events.filter(date__gte=today).count()
        
        context.update({
            'staff_profile': staff_profile,
            'events': events,
            'total_events': events.count(),
            'total_registrations': total_registrations,
            'upcoming_count': upcoming,
            'today': today,
        })
        return context


# =====================================================
# EVENT VIEWS
# =====================================================

class EventListView(ListView):
    """List all events with search and filtering"""
    model = Event
    template_name = 'event/event_list.html'
    context_object_name = 'events'
    paginate_by = 9

    def get_queryset(self):
        queryset = Event.objects.all().select_related('created_by__user')

        # Search functionality
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(venue__icontains=search_query)
            )

        # Sort functionality
        sort = self.request.GET.get('sort', '')
        if sort == 'date_asc':
            queryset = queryset.order_by('date')
        elif sort == 'date_desc':
            queryset = queryset.order_by('-date')
        elif sort == 'title':
            queryset = queryset.order_by('title')
        else:
            queryset = queryset.order_by('-date')

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['sort'] = self.request.GET.get('sort', '')
        
        # Add registration info and can_register flag per event
        context['search_query'] = self.request.GET.get('search', '')
        context['sort'] = self.request.GET.get('sort', '')

        try:
            student_profile = None
            registered_events = set()
            if self.request.user.is_authenticated and self.request.user.is_student():
                try:
                    student_profile = StudentProfile.objects.get(user=self.request.user)
                    registered_events = set(
                        Registration.objects.filter(student=student_profile).values_list('event_id', flat=True)
                    )
                except StudentProfile.DoesNotExist:
                    student_profile = None

            for event in context['events']:
                # available seats
                event.available_seats = max(0, event.seat_limit - event.registration_set.count()) if event.seat_limit > 0 else '∞'
                # is_registered
                event.is_registered = event.id in registered_events
                # can_register: only for authenticated students who are not registered and seats available
                if self.request.user.is_authenticated and self.request.user.is_student():
                    if not event.is_registered:
                        if event.seat_limit == 0:
                            event.can_register = True
                        else:
                            event.can_register = (event.registration_set.count() < event.seat_limit)
                    else:
                        event.can_register = False
                else:
                    event.can_register = False
        except Exception:
            pass

        return context


class EventDetailView(DetailView):
    """View event details"""
    model = Event
    template_name = 'event/event_form.html'
    context_object_name = 'event'


class EventCreateView(StaffRequiredMixin, CreateView):
    """Create a new event"""
    model = Event
    form_class = EventForm
    template_name = 'event/event_form.html'
    success_url = reverse_lazy('Sub_cult:staff_dashboard')

    def form_valid(self, form):
        staff_profile = StaffProfile.objects.get(user=self.request.user)
        form.instance.created_by = staff_profile
        messages.success(self.request, "Event created successfully!")
        return super().form_valid(form)


class EventUpdateView(StaffRequiredMixin, UpdateView):
    """Update an event"""
    model = Event
    form_class = EventForm
    template_name = 'event/event_form.html'
    success_url = reverse_lazy('Sub_cult:event_list')

    def get_queryset(self):
        staff_profile = StaffProfile.objects.get(user=self.request.user)
        return Event.objects.filter(created_by=staff_profile)

    def form_valid(self, form):
        messages.success(self.request, "Event updated successfully!")
        return super().form_valid(form)


class EventDeleteView(StaffRequiredMixin, DeleteView):
    """Delete an event"""
    model = Event
    template_name = 'event/event_confirm_delete.html'
    success_url = reverse_lazy('Sub_cult:event_list')

    def get_queryset(self):
        staff_profile = StaffProfile.objects.get(user=self.request.user)
        return Event.objects.filter(created_by=staff_profile)

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Event deleted successfully!")
        return super().delete(request, *args, **kwargs)


# =====================================================
# REGISTRATION VIEWS
# =====================================================

class EventRegisterView(StudentRequiredMixin, View):
    """Register student for an event"""
    
    def post(self, request, event_id):
        event = get_object_or_404(Event, id=event_id)
        student_profile = StudentProfile.objects.get(user=request.user)
        
        # Check if already registered
        if Registration.objects.filter(student=student_profile, event=event).exists():
            messages.warning(request, "You are already registered for this event!")
            return redirect('Sub_cult:event_detail', pk=event_id)
        
        # Check seat limit
        if event.seat_limit > 0:
            current_registrations = event.registration_set.count()
            if current_registrations >= event.seat_limit:
                messages.error(request, "This event is full!")
                return redirect('Sub_cult:event_detail', pk=event_id)
        
        # Create registration
        Registration.objects.create(student=student_profile, event=event)
        messages.success(request, "Successfully registered for the event!")
        return redirect('Sub_cult:student_dashboard')


class EventUnregisterView(StudentRequiredMixin, View):
    """Unregister student from an event"""
    
    def post(self, request, event_id):
        event = get_object_or_404(Event, id=event_id)
        student_profile = StudentProfile.objects.get(user=request.user)
        
        registration = Registration.objects.filter(student=student_profile, event=event)
        if registration.exists():
            registration.delete()
            messages.success(request, "Successfully unregistered from the event!")
        else:
            messages.warning(request, "You are not registered for this event!")
        
        return redirect('Sub_cult:student_dashboard')


class EventRegistrationsView(StaffRequiredMixin, ListView):
    """View registrations for a staff member's event"""
    template_name = 'event/event_registrations.html'
    context_object_name = 'registrations'
    paginate_by = 20

    def get_queryset(self):
        event_id = self.kwargs.get('pk')
        event = get_object_or_404(Event, id=event_id)
        
        # Check if user is staff who created this event
        staff_profile = StaffProfile.objects.get(user=self.request.user)
        if event.created_by != staff_profile:
            return Registration.objects.none()
        
        return Registration.objects.filter(event=event).select_related('student__user')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event_id = self.kwargs.get('pk')
        context['event'] = get_object_or_404(Event, id=event_id)
        return context


# =====================================================
# UTILITY VIEWS
# =====================================================

class HomeView(TemplateView):
    """Home page view"""
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_events'] = Event.objects.count()
        context['total_registrations'] = Registration.objects.count()
        return context


class ProfileView(LoginRequiredMixin, TemplateView):
    """User profile view"""
    template_name = 'profile.html'
    login_url = 'student_login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        if user.is_student():
            try:
                context['profile'] = StudentProfile.objects.get(user=user)
                context['profile_type'] = 'student'
            except StudentProfile.DoesNotExist:
                pass
        elif user.is_staff_member():
            try:
                context['profile'] = StaffProfile.objects.get(user=user)
                context['profile_type'] = 'staff'
            except StaffProfile.DoesNotExist:
                pass
        
        return context

