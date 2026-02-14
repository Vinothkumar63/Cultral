from Sub_cult.models import College

colleges_list = [
    'University of Technology',
    'Arts & Science College', 
    'Engineering Institute',
    'Business School',
    'Medical College'
]

for college_name in colleges_list:
    college, created = College.objects.get_or_create(name=college_name)
    status = 'Created' if created else 'Exists'
    print(f'{status}: {college_name}')

print('\nTotal colleges: ', College.objects.count())
