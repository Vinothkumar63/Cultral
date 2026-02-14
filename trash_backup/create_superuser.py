import django
import os
import sys

# Add the Main_cult directory to the path
sys.path.insert(0, 'c:\\Users\\vinot\\OneDrive\\Desktop\\Cultral\\Main_cult')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Main_cult.settings')
django.setup()

from Sub_cult.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@example.com',
        password='admin123',
        role='admin'
    )
    print("Superuser 'admin' created successfully!")
else:
    print("Superuser 'admin' already exists.")
