import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Main_cult.settings')
import django
django.setup()
from Sub_cult.models import User, College, StudentProfile
from django.contrib.auth import authenticate

# Ensure at least one college exists
college = College.objects.first()
if not college:
    college = College.objects.create(name='Default College')
    print('Created default college:', college.name)

# Find available username student1, student2...
base = 'student'
i = 1
while True:
    username = f"{base}{i}"
    if not User.objects.filter(username=username).exists():
        break
    i += 1

email = f"{username}@example.com"
password = 'student123'
register_no = f"S{i:04d}"

# Create user
user = User.objects.create_user(username=username, email=email, password=password, role='student')
# Create profile
student_profile = StudentProfile.objects.create(user=user, college=college, register_no=register_no)

print('Created student account:')
print(' username:', username)
print(' email:', email)
print(' password:', password)
print(' college:', college.name)
print(' register_no:', register_no)

# Verify authentication
auth = authenticate(username=username, password=password)
if auth is not None:
    print('Authentication test: SUCCESS')
else:
    print('Authentication test: FAILED')
