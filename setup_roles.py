import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management.settings')
django.setup()

from django.contrib.auth.models import Group

groups = ['Student', 'Advisor', 'HOD', 'Office', 'Principal']

for group_name in groups:
    group, created = Group.objects.get_or_create(name=group_name)
    if created:
        print(f"Created group: {group_name}")
    else:
        print(f"Group {group_name} already exists")
