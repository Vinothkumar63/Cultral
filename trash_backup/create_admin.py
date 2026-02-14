from Sub_cult.models import User

# Delete if exists
User.objects.filter(username='admin').delete()

# Create superuser
User.objects.create_superuser(
    username='admin',
    password='admin123',
    role='admin'
)
print("Superuser 'admin' created successfully!")
