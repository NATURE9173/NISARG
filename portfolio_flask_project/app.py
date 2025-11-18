from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'change-me-to-a-secure-random-key')

SITE = {
    'name': 'Nisarg Kutwal',
    'title': 'Software Engineer · Researcher · Triathlete',
    'email': 'kutwalnisarg@gmail.com',
    'location': 'Pune, Maharashtra, India',
    'linkedin': 'https://www.linkedin.com/in/nisarg-kutwal-0509521a0/',
    'phone': '+91 7559298112',
    'age': '23',
    'height': '172 cm',
    'weight': '67 kg',
    'bmi': '23 (Goal: 20)',
    'goals': ['Elite-level sprint triathlon performance', 'Body recomposition (fat loss)', 'Strength training comeback']
}

PROJECTS = [
    {
        'title': 'SecurePatch',
        'subtitle': 'Automated patch generation & deployment',
        'description': 'Research project: "SecurePatch: An Integrated Framework for Automated Patch Generation, Verification, and Authenticated Deployment".',
        'link': '#research'
    },
    {
        'title': 'Lab Booking System (Flask + CSV)',
        'subtitle': 'Booking system with overlap prevention & admin dashboard',
        'description': 'A Flask app that allows booking of lab slots with CSV backend, admin login, and export features.',
        'link': '#projects'
    }
]

RESEARCH = [
    {
        'title': 'SecurePatch',
        'description': 'A research paper authored by Nisarg Kutwal titled "SecurePatch: An Integrated Framework for Automated Patch Generation, Verification, and Authenticated Deployment" focusing on secure, automated patching workflows.',
        'year': 2025,
        'status': 'In progress'
    }
]

TRIATHLON = {
    'goal': 'Elite-level sprint triathlon performance',
    'best_result': 'Runner-up in first triathlon — 2 hours 2 minutes (March 22, 2025)',
    'current_performance': {
        'swim': '500m',
        'bike': '15 km',
        'run': '3 km',
        'total_time': '1 hour 48 minutes (training baseline)'
    },
    'training_preferences': {
        'rest_day': 'Sunday only',
        'swim_daily': True,
        'avoid_swim_run_same_day': True,
        'pool_closed_saturday': True,
        'pool_closed_sunday': True
    }
}

@app.route('/')
def index():
    return render_template('index.html', site=SITE, projects=PROJECTS)

@app.route('/about')
def about():
    return render_template('about.html', site=SITE)

@app.route('/projects')
def projects():
    return render_template('projects.html', site=SITE, projects=PROJECTS)

@app.route('/research')
def research():
    return render_template('research.html', site=SITE, research=RESEARCH)

@app.route('/triathlon')
def triathlon():
    return render_template('triathlon.html', site=SITE, triathlon=TRIATHLON)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        timestamp = datetime.utcnow().isoformat()
        data = f"{timestamp} | {name} | {email} | {message}\n"
        os.makedirs('data', exist_ok=True)
        with open('data/messages.txt', 'a', encoding='utf-8') as f:
            f.write(data)
        flash('Thanks for your message! I saved it locally (development).', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', site=SITE)

@app.route('/resume')
def resume():
    return send_from_directory(os.path.join(app.root_path, 'static', 'assets'), 'resume.pdf')

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html', site=SITE), 404

if __name__ == '__main__':
    app.run(debug=True)
