# Cultural Hub - Event Management System

A Django-based web application for managing cultural events, designed for colleges and universities with role-based access for students and staff.

## Features

- **User Authentication**: Separate login/signup for students and staff
- **Role-Based Access Control**: Different views and permissions for students and staff
- **Event Management**: Create, update, and manage cultural events
- **Event Registration**: Students can browse and register for events
- **Admin Dashboard**: Comprehensive dashboards for both students and staff
- **Responsive Design**: Mobile-friendly Bootstrap 5 interface
- **Event Posters**: Image upload support for event posters
- **Seat Management**: Limited capacity event registration

## Project Structure

```
Main_cult/
│
├── Main_cult/                 # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── Sub_cult/                  # Main Django app
│   ├── migrations/            # Database migrations
│   ├── templates/             # HTML templates
│   │   ├── base.html         # Base template with navigation
│   │   ├── student/
│   │   │   ├── dashboard.html     # Student dashboard
│   │   │   └── event_card.html    # Event card component
│   │   ├── staff/
│   │   │   └── dashboard.html     # Staff dashboard
│   │   ├── registration/
│   │   │   ├── student_login.html
│   │   │   ├── student_signup.html
│   │   │   ├── staff_login.html
│   │   │   └── staff_signup.html
│   │   └── event/
│   │       ├── event_form.html    # Create/Edit event form
│   │       └── event_list.html    # List all events
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css      # Custom styles
│   │   └── js/
│   │       └── main.js        # JavaScript utilities
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── media/                     # User-uploaded files (posters, etc.)
├── static/                    # Collected static files
├── db.sqlite3                 # SQLite database
├── manage.py                  # Django management script
└── requirements.txt           # Python dependencies
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Steps

1. **Clone the repository**
   ```bash
   cd Main_cult
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure settings**
   - Update `Main_cult/settings.py` with your configuration
   - Set `SECRET_KEY`, `DEBUG`, and `ALLOWED_HOSTS`

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Collect static files**
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://127.0.0.1:8000/` in your browser.

## Templates Overview

### Base Template (`base.html`)
- Responsive navigation bar
- User authentication menu
- Message/alert display
- Footer with social links
- Bootstrap 5 integration
- Font Awesome icons

### Student Templates

#### Dashboard (`student/dashboard.html`)
- Welcome section with user info
- Statistics (registered events, upcoming events, college info)
- My event registrations table
- Available events to browse
- Quick registration functionality

#### Event Card (`student/event_card.html`)
- Event poster image
- Title and truncated description
- Date, time, venue badges
- Available seats display
- Register/Already registered button
- Event details link

### Staff Templates

#### Dashboard (`staff/dashboard.html`)
- Welcome section
- Statistics (total events, registrations, upcoming count)
- Quick action buttons (Create Event, View All Events)
- Staff-created events management table
- Event status indicators
- CRUD action buttons

### Authentication Templates

#### Student Login (`registration/student_login.html`)
- Username and password fields
- Remember me checkbox
- Sign up link
- Styled with primary color scheme

#### Staff Login (`registration/staff_login.html`)
- Username and password fields
- Remember me checkbox
- Sign up link
- Styled with success color scheme

#### Student Signup (`registration/student_signup.html`)
- Username, password, name fields
- Email, registration number fields
- College selection dropdown
- Form validation messages
- Login link for existing users

#### Staff Signup (`registration/staff_signup.html`)
- Username, password, name fields
- Email field
- College selection dropdown
- Form validation messages
- Login link for existing users

### Event Templates

#### Event Form (`event/event_form.html`)
- Title input
- Description textarea
- Date and time pickers
- Venue input
- Seat limit field
- Poster image upload
- Current poster preview
- Save and cancel buttons
- Form validation

#### Event List (`event/event_list.html`)
- Page title and action buttons
- Search functionality
- Sort options (date, title)
- Event grid display
- Event cards with details
- Pagination support
- Staff edit/delete options
- Empty state message

## Static Files

### CSS (`static/css/style.css`)

Features:
- CSS Custom Properties (variables)
- Responsive grid system
- Card styles with hover effects
- Button styles and states
- Form styling
- Badge and label styles
- Alert/message styling
- Navbar customization
- Pagination styles
- Animations and transitions
- Scrollbar styling
- Mobile-first responsive design

Key Classes:
- `.event-card`: Styled event container
- `.badge`: Styled badges for info
- `.hover-shadow`: Hover shadow effect
- `.bg-gradient-*`: Gradient backgrounds
- `.event-poster`: Image container styling

### JavaScript (`static/js/main.js`)

Features:
- Form validation helper
- Delete confirmation dialogs
- Auto-closing alerts
- Active navigation link detection
- Bootstrap popover/tooltip initialization
- Toast notification system
- Utility functions for common tasks

Key Functions:
```javascript
CulturalHub.showToast(message, type)      // Show notification
CulturalHub.formatDate(dateString)        // Format dates
CulturalHub.formatTime(timeString)        // Format times
CulturalHub.showLoadingState(button)      // Button loading state
CulturalHub.getCSRFToken()                // Get CSRF token
CulturalHub.apiCall(url, options)         // Make API calls
CulturalHub.copyToClipboard(text)         // Copy utility
```

## Styling

### Color Scheme
- **Primary**: `#0d6efd` (Blue) - Main actions
- **Success**: `#198754` (Green) - Staff actions
- **Danger**: `#dc3545` (Red) - Delete actions
- **Warning**: `#ffc107` (Yellow) - Caution actions
- **Info**: `#0dcaf0` (Cyan) - Information

### Bootstrap Integration
- Bootstrap 5.3.0 CDN
- Font Awesome 6.4.0 icons
- Custom CSS for additional styling
- Responsive breakpoints for mobile optimization

## Database Models

### User Model
- Custom AbstractUser with role choices
- Roles: Student, Staff, Admin
- Methods: `is_student()`, `is_staff_member()`, `is_admin()`

### StudentProfile
- Links to User model
- College association
- Registration number

### StaffProfile
- Links to User model
- College association

### Event
- Title, description, date, time
- Venue information
- Poster image
- Created by staff member
- Seat limit for capacity management

### Registration
- Event and student association
- Registration timestamp
- Unique constraint on (event, student)

## Usage Examples

### For Students
1. Sign up with registration number
2. Login to student dashboard
3. Browse available events
4. Register for events
5. View registration status
6. Access event details

### For Staff
1. Sign up as staff
2. Login to staff dashboard
3. Create new events with details and poster
4. Manage event registrations
5. Update event information
6. Delete completed events
7. View registration statistics

## Configuration

### Required Settings (`settings.py`)

```python
INSTALLED_APPS = [
    # ... other apps
    'Sub_cult',
    'crispy_forms',
    'crispy_bootstrap5',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'Sub_cult', 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'Main_cult', 'static'),
]

AUTH_USER_MODEL = 'Sub_cult.User'
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
```

### URL Configuration (`urls.py`)

```python
urlpatterns = [
    # ... other patterns
    path('admin/', admin.site.urls),
    path('', include('Sub_cult.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## Dependencies

- **Django 4.2.7**: Web framework
- **Pillow**: Image processing for posters
- **django-crispy-forms**: Form rendering
- **crispy-bootstrap5**: Bootstrap 5 form styles
- **python-decouple**: Environment variable management
- **psycopg2-binary**: PostgreSQL database adapter
- **gunicorn**: Production WSGI server
- **whitenoise**: Static file serving

## Security Features

- CSRF protection on all forms
- Password hashing for user accounts
- SQL injection prevention via ORM
- XSS protection via template escaping
- Role-based access control
- Secure session management

## Performance Optimization

- Database query optimization with select_related/prefetch_related
- Static file compression (whitenoise)
- Lazy loading for images
- Pagination for large datasets
- CSS/JS minification in production
- CDN for Bootstrap and Font Awesome

## Responsive Design

- Mobile-first approach
- Bootstrap 5 grid system
- Flexible images and media
- Touch-friendly buttons
- Optimized for screens from 320px to 4K

Breakpoints:
- `xs` (< 576px): Mobile phones
- `sm` (≥ 576px): Tablets
- `md` (≥ 768px): Small desktops
- `lg` (≥ 992px): Desktops
- `xl` (≥ 1200px): Large desktops

## Future Enhancements

- Email notifications for events
- Event categories/tags
- Student ratings/reviews
- Event search filters
- QR code attendance tracking
- Payment integration for paid events
- Export registration lists
- Event calendar view
- Push notifications

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions, please reach out to the development team.

## Version

**Version 1.0.0** - Initial Release

---

**Last Updated**: November 2025
