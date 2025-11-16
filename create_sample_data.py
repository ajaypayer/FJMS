
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freelancehub.settings')
django.setup()

from django.contrib.auth import get_user_model
from clients.models import Job, ClientProfile
from freelancers.models import FreelancerProfile, Experience
from datetime import date, timedelta

User = get_user_model()

print("Creating sample data...")

# Create Client Users
client1 = User.objects.create_user(
    username='tech.innovations@example.com',
    email='tech.innovations@example.com',
    password='password123',
    full_name='Tech Innovations Inc.',
    user_type='client'
)

client2 = User.objects.create_user(
    username='startup.hub@example.com',
    email='startup.hub@example.com',
    password='password123',
    full_name='StartupHub',
    user_type='client'
)

# Create Client Profiles
ClientProfile.objects.create(
    user=client1,
    company_name='Tech Innovations Inc.',
    phone='+91 98765 43210',
    location='Mumbai, India',
    bio='Leading technology company specializing in e-commerce solutions.'
)

ClientProfile.objects.create(
    user=client2,
    company_name='StartupHub',
    phone='+91 98765 43211',
    location='Bangalore, India',
    bio='Innovative startup building productivity apps.'
)

# Create Jobs
job1 = Job.objects.create(
    client=client1,
    title='React Developer for E-commerce Site',
    description='Looking for an experienced React developer to build a modern e-commerce platform with advanced features. Must have 5+ years experience with React, TypeScript, and Tailwind CSS. The project includes building a responsive UI, integrating payment gateways, and creating an admin dashboard.',
    budget_min=50000,
    budget_max=100000,
    deadline=date.today() + timedelta(days=45),
    skills_required='React, TypeScript, Tailwind CSS',
    status='open'
)

job2 = Job.objects.create(
    client=client2,
    title='UI/UX Designer for Mobile App',
    description='Need a creative designer to design user interfaces for iOS and Android app focused on productivity. Design modern, intuitive interfaces that enhance user experience. Must be proficient in Figma and have experience with mobile design patterns.',
    budget_min=15000,
    budget_max=25000,
    deadline=date.today() + timedelta(days=30),
    skills_required='Figma, UI Design, UX Design, Mobile Design',
    status='open'
)

job3 = Job.objects.create(
    client=client1,
    title='Full Stack Developer for SaaS Platform',
    description='Experienced full-stack developer with expertise in Node.js, React, and PostgreSQL. Build a scalable SaaS platform from scratch with modern architecture. Knowledge of AWS, Docker, and CI/CD pipelines required.',
    budget_min=80000,
    budget_max=120000,
    deadline=date.today() + timedelta(days=60),
    skills_required='Node.js, React, PostgreSQL, AWS',
    status='open'
)

# Create Freelancer Users
freelancer1 = User.objects.create_user(
    username='jane.smith@example.com',
    email='jane.smith@example.com',
    password='password123',
    full_name='Jane Smith',
    user_type='freelancer'
)

freelancer2 = User.objects.create_user(
    username='john.doe@example.com',
    email='john.doe@example.com',
    password='password123',
    full_name='John Doe',
    user_type='freelancer'
)

# Create Freelancer Profiles
profile1 = FreelancerProfile.objects.create(
    user=freelancer1,
    professional_title='Senior UI/UX Designer',
    phone='+91 98765 43210',
    location='Mumbai, Maharashtra',
    hourly_rate=4400,
    bio='Award-winning designer with 6+ years of experience creating beautiful and functional user interfaces for web and mobile applications.',
    skills='UI Design, UX Design, Figma, Adobe XO, Prototyping'
)

profile2 = FreelancerProfile.objects.create(
    user=freelancer2,
    professional_title='Full Stack Developer',
    phone='+91 98765 43212',
    location='Pune, Maharashtra',
    hourly_rate=5000,
    bio='Experienced full-stack developer with expertise in building scalable web applications using modern technologies.',
    skills='React, Node.js, Python, Django, PostgreSQL, AWS'
)

# Create Experience entries
Experience.objects.create(
    freelancer_profile=profile1,
    title='Senior Designer',
    company='DesignCo',
    start_date=date(2020, 1, 1),
    end_date=None,
    is_current=True,
    description='Leading design projects for major clients'
)

Experience.objects.create(
    freelancer_profile=profile1,
    title='UI/UX Designer',
    company='CreativeHub',
    start_date=date(2017, 6, 1),
    end_date=date(2020, 12, 31),
    is_current=False,
    description='Designed user interfaces for mobile and web applications'
)

Experience.objects.create(
    freelancer_profile=profile2,
    title='Senior Developer',
    company='TechStart',
    start_date=date(2019, 3, 1),
    end_date=None,
    is_current=True,
    description='Building scalable web applications with React and Node.js'
)

print("\n✅ Sample data created successfully!")
print("\n=== Login Credentials ===")
print("\nAdmin:")
print("  Username: admin")
print("  Password: (set during createsuperuser)")
print("\nClient 1:")
print("  Email: tech.innovations@example.com")
print("  Password: password123")
print("\nClient 2:")
print("  Email: startup.hub@example.com")
print("  Password: password123")
print("\nFreelancer 1:")
print("  Email: jane.smith@example.com")
print("  Password: password123")
print("\nFreelancer 2:")
print("  Email: john.doe@example.com")
print("  Password: password123")
print("\n=== Jobs Created ===")
print(f"1. {job1.title}")
print(f"2. {job2.title}")
print(f"3. {job3.title}")
print("\nYou can now test the platform with these sample users and jobs!")
