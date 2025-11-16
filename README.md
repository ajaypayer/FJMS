# FreelanceHub - Freelance Job System

A Django-based platform connecting clients with freelancers for project collaboration.

## Features

### For Clients
- Post job opportunities with budget and requirements
- Review freelancer proposals
- Manage applications and projects
- Direct messaging with freelancers
- Profile management

### For Freelancers
- Browse available jobs
- Submit proposals with rates and timelines
- Track proposal status
- Manage active projects
- Direct messaging with clients
- Profile and skills management

## Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Apply database migrations:**
```bash
py manage.py migrate
```

3. **Create a superuser (admin account):**
```bash
py manage.py createsuperuser
```

4. **Run the development server:**
```bash
py manage.py runserver
```

5. **Access the application:**
- Main site: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
Freelance_Job_System/
├── accounts/          # User authentication and management
├── clients/           # Client-specific features (jobs, applications, messages)
├── freelancers/       # Freelancer features (proposals, projects)
├── freelancehub/      # Project settings and configuration
├── static/            # CSS and JavaScript files
├── templates/         # HTML templates
└── manage.py          # Django management script
```

## Database Models

### User (accounts)
- Custom user model with client/freelancer type
- Email-based authentication

### Client Models
- **ClientProfile**: Extended profile information
- **Job**: Job postings with budget, deadline, skills
- **Application**: Freelancer proposals to jobs
- **Message**: Direct messaging system

### Freelancer Models
- **FreelancerProfile**: Professional info, skills, rates
- **Experience**: Work history
- **Project**: Active/completed projects

## Usage

### Creating an Account
1. Click "Get Started" or "Login"
2. Select "Create Account"
3. Choose account type (Client or Freelancer)
4. Fill in your details

### For Clients
1. Log in to access your dashboard
2. Click "Post a Job" to create opportunities
3. Review applications from freelancers
4. Accept proposals and manage projects

### For Freelancers
1. Log in to access job listings
2. Browse available jobs
3. Submit proposals with your rate and timeline
4. Track your proposals and active projects

## Development

### Running Migrations
After model changes:
```bash
py manage.py makemigrations
py manage.py migrate
```

### Static Files
Collect static files for production:
```bash
py manage.py collectstatic
```

## Configuration

Edit `freelancehub/settings.py` for:
- Database configuration
- Email backend settings
- Security settings (SECRET_KEY, DEBUG, ALLOWED_HOSTS)

## License

This project is for educational and development purposes.
