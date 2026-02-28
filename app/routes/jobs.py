from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import db, Job, Application, User
from datetime import datetime

jobs_bp = Blueprint('jobs', __name__, url_prefix='/jobs')

@jobs_bp.route('/')
def browse_jobs():
    """Browse all job listings with filters"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    location = request.args.get('location', '')
    category = request.args.get('category', '')
    job_type = request.args.get('job_type', '')
    
    query = Job.query.filter_by(is_active=True, is_filled=False)
    
    if search:
        query = query.filter(
            (Job.title.ilike(f'%{search}%')) |
            (Job.description.ilike(f'%{search}%')) |
            (Job.company_name.ilike(f'%{search}%'))
        )
    
    if location:
        query = query.filter(Job.location.ilike(f'%{location}%'))
    
    if category:
        query = query.filter(Job.category == category)
    
    if job_type:
        query = query.filter(Job.job_type == job_type)
    
    # Order by most recent
    jobs = query.order_by(Job.created_at.desc()).paginate(page=page, per_page=12)
    
    return render_template('jobs/browse.html', jobs=jobs, search=search, 
                         location=location, category=category, job_type=job_type)

@jobs_bp.route('/<int:job_id>')
def view_job(job_id):
    """View job details"""
    job = Job.query.get_or_404(job_id)
    
    # Check if current user applied
    user_applied = False
    if current_user.is_authenticated:
        user_applied = Application.query.filter_by(
            job_id=job_id, 
            applicant_id=current_user.id
        ).first() is not None
    
    return render_template('jobs/view_job.html', job=job, user_applied=user_applied)

@jobs_bp.route('/post', methods=['GET', 'POST'])
@login_required
def post_job():
    """Post a new job (employers only)"""
    if current_user.user_type != 'employer':
        flash('Only employers can post jobs', 'danger')
        return redirect(url_for('jobs.browse_jobs'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        requirements = request.form.get('requirements')
        salary = request.form.get('salary')
        location = request.form.get('location')
        category = request.form.get('category')
        job_type = request.form.get('job_type')
        
        if not all([title, description, location, category]):
            flash('Please fill in all required fields', 'danger')
            return redirect(url_for('jobs.post_job'))
        
        job = Job(
            title=title,
            description=description,
            requirements=requirements,
            salary=salary,
            location=location,
            category=category,
            job_type=job_type,
            company_name=current_user.company_name or current_user.full_name,
            employer_id=current_user.id
        )
        
        db.session.add(job)
        db.session.commit()
        
        flash('Job posted successfully!', 'success')
        return redirect(url_for('jobs.my_jobs'))
    
    return render_template('jobs/post_job.html')

@jobs_bp.route('/my-jobs')
@login_required
def my_jobs():
    """View all jobs posted by current employer"""
    if current_user.user_type != 'employer':
        flash('Only employers can view this page', 'danger')
        return redirect(url_for('jobs.browse_jobs'))
    
    page = request.args.get('page', 1, type=int)
    jobs = Job.query.filter_by(employer_id=current_user.id).order_by(
        Job.created_at.desc()
    ).paginate(page=page, per_page=10)
    
    return render_template('jobs/my_jobs.html', jobs=jobs)

@jobs_bp.route('/<int:job_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_job(job_id):
    """Edit a job listing"""
    job = Job.query.get_or_404(job_id)
    
    if job.employer_id != current_user.id:
        flash('You cannot edit this job', 'danger')
        return redirect(url_for('jobs.my_jobs'))
    
    if request.method == 'POST':
        job.title = request.form.get('title')
        job.description = request.form.get('description')
        job.requirements = request.form.get('requirements')
        job.salary = request.form.get('salary')
        job.location = request.form.get('location')
        job.category = request.form.get('category')
        job.job_type = request.form.get('job_type')
        job.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Job updated successfully!', 'success')
        return redirect(url_for('jobs.my_jobs'))
    
    return render_template('jobs/edit_job.html', job=job)

@jobs_bp.route('/<int:job_id>/delete', methods=['POST'])
@login_required
def delete_job(job_id):
    """Delete a job listing"""
    job = Job.query.get_or_404(job_id)
    
    if job.employer_id != current_user.id:
        flash('You cannot delete this job', 'danger')
        return redirect(url_for('jobs.my_jobs'))
    
    db.session.delete(job)
    db.session.commit()
    
    flash('Job deleted successfully!', 'success')
    return redirect(url_for('jobs.my_jobs'))

@jobs_bp.route('/<int:job_id>/apply', methods=['POST'])
@login_required
def apply_job(job_id):
    """Apply for a job"""
    if current_user.user_type != 'job_seeker':
        flash('Only job seekers can apply', 'danger')
        return redirect(url_for('jobs.view_job', job_id=job_id))
    
    job = Job.query.get_or_404(job_id)
    
    # Check if already applied
    existing = Application.query.filter_by(
        job_id=job_id,
        applicant_id=current_user.id
    ).first()
    
    if existing:
        flash('You have already applied for this job', 'warning')
        return redirect(url_for('jobs.view_job', job_id=job_id))
    
    cover_letter = request.form.get('cover_letter', '')
    
    application = Application(
        job_id=job_id,
        applicant_id=current_user.id,
        cover_letter=cover_letter
    )
    
    db.session.add(application)
    db.session.commit()
    
    flash('Application submitted successfully!', 'success')
    return redirect(url_for('jobs.view_job', job_id=job_id))

@jobs_bp.route('/<int:job_id>/applications')
@login_required
def view_applications(job_id):
    """View applications for a job (employer only)"""
    job = Job.query.get_or_404(job_id)
    
    if job.employer_id != current_user.id:
        flash('You cannot view applications for this job', 'danger')
        return redirect(url_for('jobs.my_jobs'))
    
    page = request.args.get('page', 1, type=int)
    applications = Application.query.filter_by(job_id=job_id).order_by(
        Application.applied_at.desc()
    ).paginate(page=page, per_page=10)
    
    return render_template('jobs/applications.html', job=job, applications=applications)

@jobs_bp.route('/application/<int:app_id>/update-status', methods=['POST'])
@login_required
def update_application_status(app_id):
    """Update application status (employer only)"""
    application = Application.query.get_or_404(app_id)
    
    if application.job.employer_id != current_user.id:
        flash('You cannot update this application', 'danger')
        return redirect(url_for('jobs.my_jobs'))
    
    status = request.form.get('status')
    if status in ['pending', 'reviewed', 'rejected', 'accepted']:
        application.status = status
        application.updated_at = datetime.utcnow()
        db.session.commit()
        flash(f'Application status updated to {status}', 'success')
    
    return redirect(url_for('jobs.view_applications', job_id=application.job_id))
