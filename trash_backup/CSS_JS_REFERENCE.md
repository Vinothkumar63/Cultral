# CSS & JavaScript Quick Reference

## CSS Classes Available

### Utility Classes

#### Spacing
```css
.mb-0 to .mb-5     /* Margin bottom */
.mt-0 to .mt-5     /* Margin top */
.py-0 to .py-5     /* Padding vertical */
.px-0 to .px-5     /* Padding horizontal */
.gap-1, .gap-2     /* Gap between items */
```

#### Text
```css
.text-primary      /* Blue text */
.text-success      /* Green text */
.text-danger       /* Red text */
.text-warning      /* Yellow text */
.text-info         /* Cyan text */
.text-muted        /* Gray text */
.text-center       /* Center aligned */
.text-end          /* Right aligned */
.text-truncate     /* Truncate overflow text */
```

#### Display
```css
.d-flex            /* Flexbox */
.d-grid            /* Grid display */
.justify-content-center
.align-items-center
.flex-grow-1       /* Grow to fill */
.flex-column       /* Vertical layout */
```

#### Backgrounds
```css
.bg-primary        /* Blue background */
.bg-success        /* Green background */
.bg-danger         /* Red background */
.bg-warning        /* Yellow background */
.bg-info           /* Cyan background */
.bg-light          /* Light background */
.bg-dark           /* Dark background */
.bg-gradient-primary   /* Gradient backgrounds */
.bg-gradient-success
.bg-gradient-danger
```

### Component Classes

#### Cards
```html
<!-- Basic card -->
<div class="card">
    <div class="card-header bg-primary text-white">
        <h5>Title</h5>
    </div>
    <div class="card-body">
        Content
    </div>
    <div class="card-footer">
        Footer
    </div>
</div>

<!-- Event card with image -->
<div class="card event-card hover-shadow">
    <img src="image.jpg" class="card-img-top event-poster" alt="">
    <div class="card-body">
        Content
    </div>
    <div class="card-footer">
        Actions
    </div>
</div>
```

#### Badges
```html
<span class="badge bg-info">
    <i class="fas fa-calendar-alt"></i> 15 Nov 2025
</span>

<span class="badge bg-success">Registered</span>
<span class="badge bg-warning">Pending</span>
<span class="badge bg-danger">Closed</span>
```

#### Buttons
```html
<button class="btn btn-primary">Primary</button>
<button class="btn btn-success">Success</button>
<button class="btn btn-danger">Danger</button>
<button class="btn btn-warning">Warning</button>

<!-- Button sizes -->
<button class="btn btn-primary btn-sm">Small</button>
<button class="btn btn-primary btn-lg">Large</button>

<!-- Button states -->
<button class="btn btn-primary" disabled>Disabled</button>
<button class="btn btn-primary loading">Loading...</button>

<!-- Button groups -->
<div class="btn-group" role="group">
    <button class="btn btn-primary">Action 1</button>
    <button class="btn btn-primary">Action 2</button>
</div>
```

#### Alerts
```html
<!-- Success alert -->
<div class="alert alert-success alert-dismissible fade show">
    <strong>Success!</strong> Operation completed.
    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
</div>

<!-- Danger alert -->
<div class="alert alert-danger">
    <i class="fas fa-exclamation-circle"></i> Error occurred.
</div>

<!-- Info alert -->
<div class="alert alert-info">
    <i class="fas fa-info-circle"></i> Information message.
</div>
```

#### Forms
```html
<div class="mb-3">
    <label for="input" class="form-label">Label</label>
    <div class="input-group">
        <span class="input-group-text">
            <i class="fas fa-user"></i>
        </span>
        <input type="text" class="form-control" id="input">
    </div>
</div>

<div class="mb-3">
    <select class="form-select">
        <option>Choose...</option>
        <option>Option 1</option>
    </select>
</div>

<div class="mb-3 form-check">
    <input type="checkbox" class="form-check-input" id="check">
    <label class="form-check-label" for="check">
        Check me out
    </label>
</div>
```

#### Tables
```html
<div class="table-responsive">
    <table class="table table-hover">
        <thead class="table-light">
            <tr>
                <th>Column</th>
                <th>Column</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Data</td>
                <td>Data</td>
            </tr>
        </tbody>
    </table>
</div>
```

#### Pagination
```html
<nav aria-label="pagination">
    <ul class="pagination justify-content-center">
        <li class="page-item">
            <a class="page-link" href="#">Previous</a>
        </li>
        <li class="page-item active">
            <span class="page-link">1</span>
        </li>
        <li class="page-item">
            <a class="page-link" href="#">2</a>
        </li>
        <li class="page-item">
            <a class="page-link" href="#">Next</a>
        </li>
    </ul>
</nav>
```

#### Navigation
```html
<nav class="navbar navbar-expand-lg navbar-dark bg-primary">
    <div class="container-fluid">
        <a class="navbar-brand" href="#">Brand</a>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ms-auto">
                <li class="nav-item">
                    <a class="nav-link active" href="#">Home</a>
                </li>
                <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle" href="#" id="dropdown">
                        Dropdown
                    </a>
                    <ul class="dropdown-menu">
                        <li><a class="dropdown-item" href="#">Action</a></li>
                    </ul>
                </li>
            </ul>
        </div>
    </div>
</nav>
```

### Custom Classes

#### Event Styling
```css
.event-card          /* Event card container */
.event-poster        /* Event image */
.event-details       /* Event info container */
.event-details span  /* Individual detail badge */
```

#### Hover Effects
```css
.hover-shadow        /* Add shadow on hover */
.hover-effect        /* Generic hover effect */
```

#### Animations
```css
.fade-in             /* Fade in animation */
.pulse               /* Pulsing animation */
.loading             /* Loading state opacity */
```

## JavaScript Functions

### Display Functions

#### Show Toast Notification
```javascript
CulturalHub.showToast('Message text', 'info');
CulturalHub.showToast('Success!', 'success');
CulturalHub.showToast('Error!', 'danger');
CulturalHub.showToast('Warning!', 'warning');
```

#### Show Loading State
```javascript
const button = document.querySelector('.btn');
const loader = CulturalHub.showLoadingState(button);
// ... do something
loader.reset(); // Restore button
```

### Utility Functions

#### Format Date
```javascript
const formatted = CulturalHub.formatDate('2025-11-15');
// Returns: "Nov 15, 2025"
```

#### Format Time
```javascript
const formatted = CulturalHub.formatTime('14:30');
// Returns: "2:30 PM"
```

#### Copy to Clipboard
```javascript
CulturalHub.copyToClipboard('Text to copy');
// Shows: "Copied to clipboard!"
```

#### Show Confirmation
```javascript
const result = await CulturalHub.showConfirm('Are you sure?');
if (result) {
    // User clicked OK
}
```

### API Functions

#### Get CSRF Token
```javascript
const token = CulturalHub.getCSRFToken();
```

#### Make API Call
```javascript
const response = await CulturalHub.apiCall('/api/endpoint', {
    method: 'POST',
    body: JSON.stringify({ data: 'value' })
});

if (response.success) {
    console.log(response.data);
} else {
    console.error(response.error);
}
```

### Manual Initialization

#### Bootstrap Tooltips
```html
<button type="button" class="btn btn-secondary" 
        data-bs-toggle="tooltip" 
        title="Tooltip text">
    Hover me
</button>

<script>
    const tooltip = new bootstrap.Tooltip(document.querySelector('.btn'));
</script>
```

#### Bootstrap Popovers
```html
<button type="button" class="btn btn-secondary" 
        data-bs-toggle="popover" 
        title="Popover Title"
        data-bs-content="Popover content">
    Click me
</button>
```

#### Bootstrap Modal
```html
<button class="btn btn-primary" data-bs-toggle="modal" data-bs-target="#exampleModal">
    Open Modal
</button>

<div class="modal fade" id="exampleModal" tabindex="-1">
    <div class="modal-dialog">
        <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">Modal Title</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
            </div>
            <div class="modal-body">
                Content...
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                <button type="button" class="btn btn-primary">Save</button>
            </div>
        </div>
    </div>
</div>
```

## Template Tags & Filters

### Common Template Tags
```django
{% load static %}
{% static 'css/style.css' %}

{% if user.is_authenticated %}
    <p>Hello {{ user.username }}</p>
{% endif %}

{% for item in items %}
    <p>{{ item.name }}</p>
{% empty %}
    <p>No items</p>
{% endfor %}

{% url 'view_name' %}
{% url 'view_name' arg1 arg2 %}
```

### Common Filters
```django
{{ text|truncatewords:20 }}
{{ date|date:"d M Y" }}
{{ time|time:"H:i" }}
{{ text|upper }}
{{ text|lower }}
{{ text|title }}
{{ text|slugify }}
{{ value|default:"N/A" }}
```

## Responsive Grid Examples

### Two Column Layout
```html
<div class="row">
    <div class="col-md-6">
        <!-- Half width on medium screens -->
    </div>
    <div class="col-md-6">
        <!-- Half width on medium screens -->
    </div>
</div>
```

### Three Column Layout
```html
<div class="row">
    <div class="col-md-4">
        <!-- 1/3 width -->
    </div>
    <div class="col-md-4">
        <!-- 1/3 width -->
    </div>
    <div class="col-md-4">
        <!-- 1/3 width -->
    </div>
</div>
```

### Responsive Event Grid
```html
<div class="row">
    <div class="col-md-6 col-lg-4 mb-4">
        <div class="card event-card">
            <!-- Full width mobile, 2 columns tablet, 3 columns desktop -->
        </div>
    </div>
</div>
```

## Color Variables

```css
:root {
    --primary: #0d6efd;
    --success: #198754;
    --danger: #dc3545;
    --warning: #ffc107;
    --info: #0dcaf0;
    --secondary: #6c757d;
    --light: #f8f9fa;
    --dark: #212529;
}
```

Use in CSS:
```css
.my-element {
    color: var(--primary);
    background-color: var(--success);
}
```

---

For more Bootstrap documentation visit: https://getbootstrap.com/docs/5.3/
