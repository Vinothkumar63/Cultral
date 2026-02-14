from Sub_cult.models import College

# Create sample colleges if they don't exist
colleges = ['University of Technology', 'Arts & Science College', 'Engineering Institute', 'Business School', 'Medical College']

for college_name in colleges:
    if not College.objects.filter(name=college_name).exists():
        College.objects.create(name=college_name)
        print(f"Created college: {college_name}")
    else:
        print(f"College already exists: {college_name}")

print("\nAll colleges:")
for college in College.objects.all():
    print(f"- {college.name}")
