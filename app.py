from flask import Flask, render_template, request, redirect, url_for, session
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_resume', methods=['POST'])
def generate_resume():
    # Collect personal details
    personal_info = {
        'full_name': request.form.get('full_name', ''),
        'email': request.form.get('email', ''),
        'phone': request.form.get('phone', ''),
        'address': request.form.get('address', ''),
        'linkedin': request.form.get('linkedin', ''),
        'portfolio': request.form.get('portfolio', ''),
        'profile_summary': request.form.get('profile_summary', '')
    }
    
    # Collect education details with grade support
    education = []
    institutions = request.form.getlist('institution[]')
    degrees = request.form.getlist('degree[]')
    fields = request.form.getlist('field[]')
    start_dates = request.form.getlist('edu_start_date[]')
    end_dates = request.form.getlist('edu_end_date[]')
    grade_types = request.form.getlist('grade_type[]')
    grade_scores = request.form.getlist('grade_score[]')
    
    for i in range(len(institutions)):
        if institutions[i] and degrees[i]:
            grade_display = ''
            if i < len(grade_scores) and grade_scores[i]:
                if i < len(grade_types) and grade_types[i] == 'cgpa':
                    grade_display = f"CGPA: {grade_scores[i]}/10"
                elif i < len(grade_types) and grade_types[i] == 'percentage':
                    grade_display = f"{grade_scores[i]}%"
            
            education.append({
                'institution': institutions[i],
                'degree': degrees[i],
                'field': fields[i] if i < len(fields) else '',
                'start_date': start_dates[i] if i < len(start_dates) else '',
                'end_date': end_dates[i] if i < len(end_dates) else '',
                'grade': grade_display
            })
    
    # Collect certifications
    certifications = []
    cert_names = request.form.getlist('cert_name[]')
    cert_orgs = request.form.getlist('cert_org[]')
    cert_dates = request.form.getlist('cert_date[]')
    cert_expiries = request.form.getlist('cert_expiry[]')
    cert_urls = request.form.getlist('cert_url[]')
    
    for i in range(len(cert_names)):
        if cert_names[i]:
            certifications.append({
                'name': cert_names[i],
                'organization': cert_orgs[i] if i < len(cert_orgs) else '',
                'date': cert_dates[i] if i < len(cert_dates) else '',
                'expiry': cert_expiries[i] if i < len(cert_expiries) else '',
                'url': cert_urls[i] if i < len(cert_urls) else ''
            })
    
    # Collect technical and non-technical skills
    technical_skills = request.form.get('technical_skills', '').split(',')
    technical_skills = [skill.strip() for skill in technical_skills if skill.strip()]
    
    non_technical_skills = request.form.get('non_technical_skills', '').split(',')
    non_technical_skills = [skill.strip() for skill in non_technical_skills if skill.strip()]
    
    # Collect work experience
    experience = []
    companies = request.form.getlist('company[]')
    positions = request.form.getlist('position[]')
    exp_start_dates = request.form.getlist('exp_start_date[]')
    exp_end_dates = request.form.getlist('exp_end_date[]')
    descriptions = request.form.getlist('exp_description[]')
    
    for i in range(len(companies)):
        if companies[i] and positions[i]:
            experience.append({
                'company': companies[i],
                'position': positions[i],
                'start_date': exp_start_dates[i] if i < len(exp_start_dates) else '',
                'end_date': exp_end_dates[i] if i < len(exp_end_dates) else '',
                'description': descriptions[i] if i < len(descriptions) else ''
            })
    
    # Collect projects
    projects = []
    project_names = request.form.getlist('project_name[]')
    project_descriptions = request.form.getlist('project_description[]')
    project_technologies = request.form.getlist('project_technologies[]')
    project_links = request.form.getlist('project_link[]')
    
    for i in range(len(project_names)):
        if project_names[i]:
            projects.append({
                'name': project_names[i],
                'description': project_descriptions[i] if i < len(project_descriptions) else '',
                'technologies': project_technologies[i] if i < len(project_technologies) else '',
                'link': project_links[i] if i < len(project_links) else ''
            })
    
    # Store data in session for display
    resume_data = {
        'personal': personal_info,
        'education': education,
        'certifications': certifications,
        'technical_skills': technical_skills,
        'non_technical_skills': non_technical_skills,
        'experience': experience,
        'projects': projects,
        'generated_date': datetime.now().strftime('%B %d, %Y')
    }
    
    session['resume_data'] = json.dumps(resume_data)
    return redirect(url_for('resume'))

@app.route('/resume')
def resume():
    resume_data_json = session.get('resume_data')
    if not resume_data_json:
        return redirect(url_for('index'))
    
    resume_data = json.loads(resume_data_json)
    return render_template('resume.html', resume=resume_data)

if __name__ == '__main__':
    app.run(debug=True)