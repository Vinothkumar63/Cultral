import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Main_cult.settings')
import django
django.setup()
from Sub_cult.models import User, StudentProfile
from django.contrib.auth import authenticate

print('Inspecting recent users (max 10)')
for u in User.objects.all().order_by('-id')[:10]:
    try:
        student_exists = StudentProfile.objects.filter(user=u).exists()
    except Exception:
        student_exists = False
    print('---')
    print('id:', u.id)
    print('username:', u.username)
    print('email:', u.email)
    print('role:', getattr(u, 'role', None))
    print('is_active:', u.is_active)
    print('has_student_profile:', student_exists)
    print('password (prefix):', (u.password[:20] if u.password else '<empty>'))
    print('has usable password:', u.has_usable_password())

print('\nTo reset a password, tell me the username and I can reset it to a temporary password for you.')
