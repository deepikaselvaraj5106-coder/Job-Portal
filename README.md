# Job Portal Web Application

A fully functional Job Portal Web Application built with Flask, SQLAlchemy, and Bootstrap. This application allows job seekers to search and apply for jobs, and employers to post and manage job listings.

## Features

### User Roles
- **Job Seekers**: Browse jobs, apply for positions, track applications
- **Employers**: Post jobs, manage listings, view applications, update application status
- **Admin**: Manage users and jobs (foundation for future expansion)

### Core Features
- **User Authentication**: Registration and login with secure password hashing
- **Job Browsing**: Search and filter jobs by title, location, category, and job type
- **Job Posting**: Employers can post jobs with detailed descriptions and requirements
- **Job Applications**: Job seekers can apply with cover letters
- **User Profiles**: Manage profile information and view company details
- **Application Management**: Employers can view and update application statuses
- **Responsive Design**: Beautiful Bootstrap-based UI that works on all devices

## Technology Stack

### Backend
- **Framework**: Flask 3.0.0
- **Database ORM**: SQLAlchemy 3.1.1
- **Authentication**: Flask-Login 0.6.3
- **Forms**: WTForms 3.1.1
- **Password Hashing**: Werkzeug 3.0.0

### Frontend
- **CSS Framework**: Bootstrap 5.3.0
- **Icons**: Bootstrap Icons 1.11.0
- **templating**: Jinja2 (built-in with Flask)

### Database
- **SQLite** (default, easily switchable to PostgreSQL for production)

## Project Structure

```
jobportal/
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── models.py                   # Database models (User, Job, Application)
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py                 # Authentication routes
│   │   ├── jobs.py                 # Job listing routes
│   │   └── user.py                 # User profile routes
│   ├── templates/
│   │   ├── base.html               # Base template with navigation
│   │   ├── index.html              # Home page
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── jobs/
│   │   │   ├── browse.html         # Browse jobs with filters
│   │   │   ├── view_job.html       # Job details
│   │   │   ├── post_job.html       # Post new job
│   │   │   ├── edit_job.html       # Edit job listing
│   │   │   ├── my_jobs.html        # Employer's job listings
│   │   │   └── applications.html   # Applications for a job
│   │   └── user/
│   │       ├── profile.html        # User profile
│   │       ├── edit_profile.html   # Edit profile
│   │       └── applications.html   # Job seeker's applications
│   └── static/
│       ├── css/                    # Custom CSS files
│       ├── js/                     # JavaScript files
│       └── images/                 # Images
├── config.py                       # Configuration for different environments
├── run.py                          # Application entry point
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### 2. Clone or Download the Project
```bash
cd jobportal
```

### 3. Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # On macOS/Linux
# or
venv\Scripts\activate         # On Windows
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Initialize the Database
The database is automatically created when the app starts, but you can manually create it:
```bash
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

### 6. Run the Application
```bash
python run.py
```

The application will start on `http://localhost:5000`

## Usage

### For Job Seekers
1. **Register**: Create an account with email and password
2. **Browse Jobs**: Search jobs by title, location, category, or job type
3. **View Details**: Click on a job to see full details and company information
4. **Apply**: Submit applications with cover letters
5. **Track Applications**: View all your applications and their statuses
6. **Update Profile**: Manage your profile information

### For Employers
1. **Register**: Create an account as an Employer
2. **Post Jobs**: Create new job listings with title, description, requirements, salary, location, category, and job type
3. **Manage Listings**: View, edit, or delete your job postings
4. **Track Applications**: View all applications for each job
5. **Update Status**: Change application status (pending, reviewed, accepted, rejected)
6. **Company Profile**: Add and manage company information

## Database Models

### User Model
- username, email, password_hash
- full_name, user_type (job_seeker/employer/admin)
- phone, location, bio
- company_name, company_website, company_description (for employers)
- is_active, created_at, updated_at

### Job Model
- title, description, requirements
- salary, location, category
- job_type, company_name
- employer_id (foreign key)
- is_active, is_filled
- created_at, updated_at, expires_at

### Application Model
- job_id, applicant_id (foreign keys)
- cover_letter, resume_url
- status (pending/reviewed/rejected/accepted)
- applied_at, updated_at

## Configuration

The application supports three environments:

- **Development**: Debug mode enabled, relaxed security settings
- **Testing**: In-memory SQLite database, CSRF disabled
- **Production**: Debug disabled, enhanced security features

Set the environment with the `FLASK_ENV` environment variable:
```bash
export FLASK_ENV=development  # macOS/Linux
set FLASK_ENV=development     # Windows
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `GET /auth/logout` - Logout user

### Jobs
- `GET /jobs/` - Browse all jobs with filters
- `GET /jobs/<id>` - View job details
- `GET /jobs/post` - Job posting form
- `POST /jobs/post` - Create new job
- `GET /jobs/<id>/edit` - Edit job form
- `POST /jobs/<id>/edit` - Update job
- `POST /jobs/<id>/delete` - Delete job
- `GET /jobs/my-jobs` - View employer's jobs
- `POST /jobs/<id>/apply` - Apply for job
- `GET /jobs/<id>/applications` - View applications for job
- `POST /jobs/application/<app_id>/update-status` - Update application status

### User
- `GET /user/profile` - View user profile
- `GET /user/profile/edit` - Edit profile form
- `POST /user/profile/edit` - Update profile
- `GET /user/applications` - View job applications (job seekers)
- `GET /user/dashboard` - User dashboard

## Future Enhancements

- Admin dashboard for system management
- Email notifications for applications
- Resume uploads and management
- Job save/bookmark feature
- Advanced analytics and reporting
- Payment integration for premium features
- Message/chat system between employers and candidates
- Interview scheduling
- API for third-party integrations
- Mobile app version

## Security Features

- Password hashing with Werkzeug
- CSRF protection on all forms
- SQL injection prevention via SQLAlchemy ORM
- Secure session cookies
- Login-required decorators on protected routes
- User authorization checks (employers can only edit their own jobs)

## Troubleshooting

### Port 5000 already in use
Change the port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database not initializing
Delete `jobportal.db` file and restart the application:
```bash
rm jobportal.db  # macOS/Linux
del jobportal.db # Windows
python run.py
```

### Import errors
Ensure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```
## Live Project:
https://job-portal-bzpg.onrender.com

## License
This project is provided as-is for educational purposes.

## Support

For issues or questions, please check the configuration and ensure all dependencies are properly installed.

---

**Version**: 1.0.0  
**Last Updated**: February 2026
