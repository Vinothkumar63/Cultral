import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Main_cult.settings')
import django
django.setup()
from Sub_cult.models import User, College, StaffProfile
from django.contrib.auth import authenticate

# Ensure at least one college exists
college = College.objects.first()
if not college:
    college = College.objects.create(name='Default College')
    print('Created default college:', college.name)

# Find available username staff1, staff2...
base = 'staff'
i = 1
while True:
    username = f"{base}{i}"
    if not User.objects.filter(username=username).exists():
        break
    i += 1

email = f"{username}@example.com"
password = 'staff123'

# Create user
user = User.objects.create_user(username=username, email=email, password=password, role='staff')
# Create profile
staff_profile = StaffProfile.objects.create(user=user, college=college)

print('Created staff account:')
print(' username:', username)
print(' email:', email)
print(' password:', password)
print(' college:', college.name)

# Verify authentication
auth = authenticate(username=username, password=password)
if auth is not None:
    print('Authentication test: SUCCESS')
else:
    print('Authentication test: FAILED')
