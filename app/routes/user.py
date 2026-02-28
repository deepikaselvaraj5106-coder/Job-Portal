from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import db, User, Application

user_bp = Blueprint('user', __name__, url_prefix='/user')

@user_bp.route('/profile')
@login_required
def view_profile():
    """View user profile"""
    return render_template('user/profile.html', user=current_user)

@user_bp.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    """Edit user profile"""
    if request.method == 'POST':
        current_user.full_name = request.form.get('full_name')
        current_user.bio = request.form.get('bio')
        current_user.phone = request.form.get('phone')
        current_user.location = request.form.get('location')
        
        if current_user.user_type == 'employer':
            current_user.company_name = request.form.get('company_name')
            current_user.company_website = request.form.get('company_website')
            current_user.company_description = request.form.get('company_description')
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('user.view_profile'))
    
    return render_template('user/edit_profile.html', user=current_user)

@user_bp.route('/applications')
@login_required
def view_applications():
    """View job applications (job seeker)"""
    if current_user.user_type != 'job_seeker':
        flash('Only job seekers can view applications', 'danger')
        return redirect(url_for('jobs.browse_jobs'))
    
    page = request.args.get('page', 1, type=int)
    applications = Application.query.filter_by(applicant_id=current_user.id).order_by(
        Application.applied_at.desc()
    ).paginate(page=page, per_page=10)
    
    return render_template('user/applications.html', applications=applications)

@user_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    if current_user.user_type == 'employer':
        return redirect(url_for('jobs.my_jobs'))
    elif current_user.user_type == 'job_seeker':
        return redirect(url_for('user.view_applications'))
    else:
        return redirect(url_for('overview.index'))
