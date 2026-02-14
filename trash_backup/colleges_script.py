from Sub_cult.models import College

# Create sample colleges
colleges_list = [
    'University of Technology',
    'Arts & Science College',
    'Engineering Institute',
    'Business School',
    'Medical College'
]

for college_name in colleges_list:
    college, created = College.objects.get_or_create(name=college_name)
    if created:
        print(f'✓ Created: {college_name}')
    else:
        print(f'✓ Already exists: {college_name}')

print('\n--- All Colleges ---')
for college in College.objects.all():
    print(f'- {college.id}: {college.name}')
