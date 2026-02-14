// =====================================
// CULTURAL HUB - MAIN JAVASCRIPT
// =====================================

document.addEventListener('DOMContentLoaded', function() {
    initializePopovers();
    initializeTooltips();
    setupEventListeners();
    setActiveNavLink();
});

// =====================================
// BOOTSTRAP POPOVERS
// =====================================

function initializePopovers() {
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

// =====================================
// BOOTSTRAP TOOLTIPS
// =====================================

function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// =====================================
// EVENT LISTENERS SETUP
// =====================================

function setupEventListeners() {
    // Form submission handlers
    setupFormValidation();
    
    // Confirm deletion
    setupDeleteConfirmation();
    
    // Close alerts after timeout
    setupAlertAutoClose();
    
    // Search functionality
    setupSearchFunctionality();
}

// =====================================
// FORM VALIDATION
// =====================================

function setupFormValidation() {
    const forms = document.querySelectorAll('form[novalidate]');
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

// =====================================
// DELETE CONFIRMATION
// =====================================

function setupDeleteConfirmation() {
    const deleteButtons = document.querySelectorAll('a[href*="delete"], button[data-action="delete"]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(event) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                event.preventDefault();
                return false;
            }
        });
    });
}

// =====================================
// AUTO CLOSE ALERTS
// =====================================

function setupAlertAutoClose() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        // Auto close after 5 seconds
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

// =====================================
// SEARCH FUNCTIONALITY
// =====================================

function setupSearchFunctionality() {
    const searchInput = document.querySelector('input[name="search"]');
    if (searchInput) {
        searchInput.addEventListener('keyup', debounce(function() {
            // Add live search functionality if needed
        }, 300));
    }
}

// =====================================
// DEBOUNCE UTILITY
// =====================================

function debounce(func, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func.apply(this, args), delay);
    };
}

// =====================================
// SET ACTIVE NAVIGATION LINK
// =====================================

function setActiveNavLink() {
    const currentLocation = location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentLocation) {
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
        } else {
            link.classList.remove('active');
            link.removeAttribute('aria-current');
        }
    });
}

// =====================================
// UTILITY FUNCTIONS
// =====================================

/**
 * Show loading state on button
 */
function showLoadingState(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '<span class="spinner"></span> Loading...';
    button.disabled = true;
    
    return {
        reset: function() {
            button.innerHTML = originalText;
            button.disabled = false;
        }
    };
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>
    `;
    
    const toastContainer = document.getElementById('toastContainer');
    if (!toastContainer) {
        const container = document.createElement('div');
        container.id = 'toastContainer';
        container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        document.body.appendChild(container);
    }
    
    const toastElement = document.createElement('div');
    toastElement.innerHTML = toastHTML;
    document.getElementById('toastContainer').appendChild(toastElement);
    
    const toast = new bootstrap.Toast(toastElement.querySelector('.toast'));
    toast.show();
    
    // Remove toast element after hide
    toastElement.addEventListener('hidden.bs.toast', () => {
        toastElement.remove();
    });
}

/**
 * Format date to readable format
 */
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

/**
 * Format time to readable format
 */
function formatTime(timeString) {
    const [hours, minutes] = timeString.split(':');
    const hour = parseInt(hours);
    const ampm = hour >= 12 ? 'PM' : 'AM';
    const displayHour = hour % 12 || 12;
    return `${displayHour}:${minutes} ${ampm}`;
}

/**
 * Copy to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showToast('Copied to clipboard!', 'success');
    }).catch(() => {
        showToast('Failed to copy to clipboard', 'danger');
    });
}

/**
 * Show confirm dialog
 */
function showConfirm(message) {
    return new Promise((resolve) => {
        const confirmResult = confirm(message);
        resolve(confirmResult);
    });
}

/**
 * Get cookie value by name
 */
function getCookie(name) {
    const cookieValue = document.cookie
        .split('; ')
        .find(row => row.startsWith(name + '='));
    return cookieValue ? cookieValue.split('=')[1] : null;
}

/**
 * Get CSRF token from cookie
 */
function getCSRFToken() {
    return getCookie('csrftoken');
}

/**
 * Make API call with CSRF token
 */
async function apiCall(url, options = {}) {
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCSRFToken()
        }
    };
    
    const finalOptions = {
        ...defaultOptions,
        ...options,
        headers: {
            ...defaultOptions.headers,
            ...options.headers
        }
    };
    
    try {
        const response = await fetch(url, finalOptions);
        return {
            success: response.ok,
            status: response.status,
            data: await response.json()
        };
    } catch (error) {
        return {
            success: false,
            error: error.message
        };
    }
}

// =====================================
// EXPORT FUNCTIONS
// =====================================

window.CulturalHub = {
    showLoadingState,
    showToast,
    formatDate,
    formatTime,
    copyToClipboard,
    showConfirm,
    getCSRFToken,
    apiCall
};
