from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, College, StudentProfile, StaffProfile, Event, Registration


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom user admin"""
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    """College admin"""
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    """Student profile admin"""
    list_display = ('user', 'college', 'register_no')
    list_filter = ('college',)
    search_fields = ('user__username', 'register_no')
    raw_id_fields = ('user', 'college')


@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    """Staff profile admin"""
    list_display = ('user', 'college')
    list_filter = ('college',)
    search_fields = ('user__username',)
    raw_id_fields = ('user', 'college')


class RegistrationInline(admin.TabularInline):
    """Inline registrations for event admin"""
    model = Registration
    extra = 0
    raw_id_fields = ('student',)
    readonly_fields = ('registered_on',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    """Event admin"""
    list_display = ('title', 'date', 'time', 'created_by', 'venue', 'seat_limit', 'registration_count')
    list_filter = ('date', 'created_by__college')
    search_fields = ('title', 'description', 'venue')
    readonly_fields = ()
    inlines = [RegistrationInline]
    raw_id_fields = ('created_by',)
    
    fieldsets = (
        ('Event Details', {
            'fields': ('title', 'description', 'poster')
        }),
        ('Schedule', {
            'fields': ('date', 'time', 'venue')
        }),
        ('Capacity', {
            'fields': ('seat_limit',)
        }),
        ('Admin Info', {
            'fields': ('created_by',),
            'classes': ('collapse',)
        }),
    )
    
    def registration_count(self, obj):
        """Display registration count"""
        return obj.registration_set.count()
    registration_count.short_description = 'Registrations'


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    """Registration admin"""
    list_display = ('event', 'student', 'registered_on')
    list_filter = ('registered_on', 'event__date')
    search_fields = ('event__title', 'student__user__username')
    readonly_fields = ('registered_on',)
    raw_id_fields = ('event', 'student')
    
    def has_add_permission(self, request):
        """Disable direct addition of registrations from admin"""
        return False
