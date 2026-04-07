import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_management.settings')
django.setup()

from django.contrib.auth.models import User, Group
from accounts.models import UserProfile, Department

from accounts.models import UserProfile, Department

def create_user(username, email, password, first_name, last_name, role_name, dept=None):
    if User.objects.filter(username=username).exists():
        print(f"User {username} already exists.")
        return User.objects.get(username=username)

    user = User.objects.create_user(username=username, email=email, password=password)
    user.first_name = first_name
    user.last_name = last_name
    user.save()

    UserProfile.objects.create(
        user=user,
        role=role_name,
        department=dept,
        phone_number="555-0100"
    )

    group = Group.objects.get(name=role_name)
    user.groups.add(group)
    
    print(f"Created {role_name}: {username}")
    return user

# Create departments
dept_cs, _ = Department.objects.get_or_create(name='Computer Science')
dept_ee, _ = Department.objects.get_or_create(name='Electrical Engineering')

print("Generating Test Users...")

# Create Admin
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@cms.edu', 'admin')

# Create Actors
student_cs = create_user('student1', 'student1@cms.edu', 'password123', 'John', 'Doe', 'Student', dept_cs)
advisor_cs = create_user('advisor1', 'advisor1@cms.edu', 'password123', 'Dr. Sarah', 'Smith', 'Advisor', dept_cs)
hod_cs = create_user('hod1', 'hod1@cms.edu', 'password123', 'Prof. Alan', 'Turing', 'HOD', dept_cs)

office1 = create_user('office1', 'office1@cms.edu', 'password123', 'Alice', 'Admin', 'Office')
principal1 = create_user('principal', 'principal@cms.edu', 'password123', 'Dr. Richard', 'Feynman', 'Principal')

print("Test users created! Use 'password123' to login as any of these users.")
