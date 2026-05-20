from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
import os
import pymysql

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_session_management'  # Replace with a secure key in production

# Directory for uploads (resumes, profile pictures)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_RESUME_EXTENSIONS = {'pdf', 'doc', 'docx'}

def get_db_connection():
    """Helper function to create and return a MySQL database connection."""
    db = pymysql.connect(
        host="localhost",
        user="root",
        password="root",
        database="jobportal",
        cursorclass=pymysql.cursors.DictCursor
    )
    return db

def init_db():
    """Initializes the database and ensures all required tables exist."""
    try:
        # Connect without database first to ensure the database itself exists
        server_db = pymysql.connect(
            host="localhost",
            user="root",
            password="root"
        )
        server_cursor = server_db.cursor()
        server_cursor.execute("CREATE DATABASE IF NOT EXISTS jobportal")
        server_cursor.close()
        server_db.close()

        # Connect to the jobportal database to create tables
        db = get_db_connection()
        cursor = db.cursor()

        # 1. users
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INT AUTO_INCREMENT PRIMARY KEY,
            fullname VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            role ENUM('candidate', 'recruiter') NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # 2. companies
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            company_id INT AUTO_INCREMENT PRIMARY KEY,
            company_name VARCHAR(200) NOT NULL,
            location VARCHAR(100),
            description TEXT
        )
        """)

        # 3. jobs
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_id INT AUTO_INCREMENT PRIMARY KEY,
            recruiter_id INT NOT NULL,
            company_id INT NOT NULL,
            title VARCHAR(200) NOT NULL,
            job_type VARCHAR(50) NOT NULL,
            location VARCHAR(100) NOT NULL,
            salary VARCHAR(100),
            skills_required TEXT,
            experience_level ENUM('Entry', 'Mid', 'Senior') DEFAULT 'Mid',
            work_model ENUM('On-site', 'Remote', 'Hybrid') DEFAULT 'On-site',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (recruiter_id) REFERENCES users(user_id) ON DELETE CASCADE,
            FOREIGN KEY (company_id) REFERENCES companies(company_id) ON DELETE CASCADE
        )
        """)

        # 4. applications
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            application_id INT AUTO_INCREMENT PRIMARY KEY,
            job_id INT NOT NULL,
            user_id INT NOT NULL,
            status ENUM('New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected') DEFAULT 'New',
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (job_id) REFERENCES jobs(job_id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 5. saved_jobs
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_jobs (
            saved_id INT AUTO_INCREMENT PRIMARY KEY,
            job_id INT NOT NULL,
            user_id INT NOT NULL,
            FOREIGN KEY (job_id) REFERENCES jobs(job_id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 6. candidate_profiles
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidate_profiles (
            profile_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT UNIQUE NOT NULL,
            headline VARCHAR(200),
            summary TEXT,
            skills TEXT,
            linkedin_url VARCHAR(300),
            github_url VARCHAR(300),
            portfolio_url VARCHAR(300),
            resume_filename VARCHAR(300),
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 7. work_experience
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS work_experience (
            exp_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            job_title VARCHAR(200) NOT NULL,
            company VARCHAR(200) NOT NULL,
            start_date VARCHAR(20),
            end_date VARCHAR(20),
            is_current TINYINT(1) DEFAULT 0,
            description TEXT,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 8. education
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS education (
            edu_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            degree VARCHAR(200) NOT NULL,
            institution VARCHAR(200) NOT NULL,
            graduation_year VARCHAR(10),
            field_of_study VARCHAR(200),
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 9. job_alerts
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS job_alerts (
            alert_id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            keywords VARCHAR(200),
            location VARCHAR(100),
            job_type VARCHAR(50),
            experience_level VARCHAR(50),
            work_model VARCHAR(50),
            frequency ENUM('Daily', 'Weekly') DEFAULT 'Weekly',
            is_active TINYINT(1) DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_sent_at TIMESTAMP NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # 10. interview_slots
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_slots (
            slot_id INT AUTO_INCREMENT PRIMARY KEY,
            application_id INT NOT NULL,
            interview_time DATETIME NOT NULL,
            duration_minutes INT DEFAULT 45,
            location_details VARCHAR(255) DEFAULT 'Online Meeting',
            status ENUM('suggested', 'accepted', 'declined') DEFAULT 'suggested',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (application_id) REFERENCES applications(application_id) ON DELETE CASCADE
        )
        """)

        db.commit()
        cursor.close()
        db.close()
        print("Database tables initialized successfully on startup.")
    except Exception as e:
        print(f"Warning: Database initialization failed: {e}")

# Run database setup immediately on import/startup
init_db()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_RESUME_EXTENSIONS


# -------------------------------------------------------------
# ROUTES — PUBLIC
# -------------------------------------------------------------

@app.route('/')
def home():
    """Home page with hero section, search, and featured jobs."""
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("""
        SELECT jobs.*, companies.company_name 
        FROM jobs 
        LEFT JOIN companies ON jobs.company_id = companies.company_id
        ORDER BY jobs.job_id DESC LIMIT 6
    """)
    featured_jobs = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('index.html', featured_jobs=featured_jobs)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login route."""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        try:
            db = get_db_connection()
            cursor = db.cursor()
            cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
            user = cursor.fetchone()
            cursor.close()
            db.close()
        except Exception as e:
            print(f"Database error during login: {e}")
            flash('Database connection failed. Please try again later.', 'danger')
            return redirect(url_for('login'))

        if user:
            session['user_id'] = user['user_id']
            session['role'] = user['role']
            session['name'] = user['fullname']
            flash('Login successful!', 'success')
            if user['role'] == 'candidate':
                return redirect(url_for('candidate_dashboard'))
            else:
                return redirect(url_for('recruiter_dashboard'))
        else:
            flash('Invalid email or password. Please try again.', 'danger')

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route."""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')
        try:
            db = get_db_connection()
        except Exception as e:
            print(e)
            flash('Database connection failed.', 'danger')
            return redirect(url_for('register'))

        cursor = db.cursor()
        cursor.execute("SELECT user_id FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            flash('Email already registered! Please log in.', 'danger')
            cursor.close()
            db.close()
            return redirect(url_for('register'))

        cursor.execute("""
            INSERT INTO users (fullname, email, password, role) VALUES (%s, %s, %s, %s)
        """, (name, email, password, role))
        db.commit()
        new_user_id = cursor.lastrowid

        # Auto-create an empty candidate profile
        if role == 'candidate':
            cursor.execute("INSERT INTO candidate_profiles (user_id) VALUES (%s)", (new_user_id,))
            db.commit()

        cursor.close()
        db.close()

        session['user_id'] = new_user_id
        session['name'] = name
        session['role'] = role

        flash('Registration successful! Welcome!', 'success')
        if role == 'recruiter':
            return redirect(url_for('recruiter_dashboard'))
        else:
            return redirect(url_for('candidate_dashboard'))

    return render_template('register.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('home'))


# -------------------------------------------------------------
# ROUTES — JOBS
# -------------------------------------------------------------

@app.route('/jobs', methods=['GET'])
def jobs():
    """Jobs listing page with advanced search and filter capabilities."""
    search_query = request.args.get('search', '')
    location_filter = request.args.get('location', '')
    job_types = request.args.getlist('job_type')
    experience_levels = request.args.getlist('experience_level')
    work_models = request.args.getlist('work_model')

    db = get_db_connection()
    cursor = db.cursor()

    query = """
        SELECT jobs.*, companies.company_name 
        FROM jobs 
        LEFT JOIN companies ON jobs.company_id = companies.company_id 
        WHERE 1=1
    """
    params = []

    if search_query:
        query += " AND (jobs.title LIKE %s OR jobs.skills_required LIKE %s)"
        params.extend(['%' + search_query + '%', '%' + search_query + '%'])
    if location_filter:
        query += " AND jobs.location LIKE %s"
        params.append('%' + location_filter + '%')
    if job_types:
        fmt = ','.join(['%s'] * len(job_types))
        query += f" AND jobs.job_type IN ({fmt})"
        params.extend(job_types)
    if experience_levels:
        fmt = ','.join(['%s'] * len(experience_levels))
        query += f" AND jobs.experience_level IN ({fmt})"
        params.extend(experience_levels)
    if work_models:
        fmt = ','.join(['%s'] * len(work_models))
        query += f" AND jobs.work_model IN ({fmt})"
        params.extend(work_models)

    query += " ORDER BY jobs.job_id DESC"

    cursor.execute(query, tuple(params))
    jobs_list = cursor.fetchall()
    cursor.close()
    db.close()

    return render_template('jobs.html', jobs=jobs_list)


@app.route('/job/<int:job_id>')
def job_details(job_id):
    """Detailed view for a specific job."""
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT jobs.*, companies.company_name 
        FROM jobs 
        JOIN companies ON jobs.company_id = companies.company_id 
        WHERE jobs.job_id = %s
    """, (job_id,))
    job = cursor.fetchone()

    if not job:
        flash('Job not found.', 'danger')
        cursor.close()
        db.close()
        return redirect(url_for('jobs'))

    cursor.execute("""
        SELECT jobs.*, companies.company_name 
        FROM jobs 
        JOIN companies ON jobs.company_id = companies.company_id 
        WHERE jobs.job_type = %s AND jobs.job_id != %s LIMIT 3
    """, (job['job_type'], job_id))
    similar_jobs = cursor.fetchall()

    # Check if the logged-in candidate has already applied & calculate skill match
    already_applied = False
    match_score = None
    matching_skills = []
    missing_skills = []
    
    if session.get('role') == 'candidate':
        cursor.execute(
            "SELECT application_id FROM applications WHERE job_id=%s AND user_id=%s",
            (job_id, session['user_id'])
        )
        already_applied = cursor.fetchone() is not None

        # Calculate Skill Match Score
        cursor.execute("SELECT skills FROM candidate_profiles WHERE user_id = %s", (session['user_id'],))
        profile = cursor.fetchone()
        if profile and profile['skills']:
            # Parse candidate skills
            candidate_skills = [s.strip().lower() for s in profile['skills'].split(',') if s.strip()]
            
            # Parse skills from job title and job description
            job_text = (job['title'] + " " + (job['skills_required'] or "")).lower()
            
            # Common tech skills dictionary for clean formatting mapping
            common_tech_skills = {
                'python': 'Python', 'javascript': 'JavaScript', 'js': 'JavaScript', 'java': 'Java', 
                'c++': 'C++', 'c#': 'C#', 'ruby': 'Ruby', 'php': 'PHP', 'html': 'HTML', 'css': 'CSS', 
                'react': 'React', 'angular': 'Angular', 'vue': 'Vue.js', 'node': 'Node.js', 
                'express': 'Express', 'flask': 'Flask', 'django': 'Django', 'sql': 'SQL', 
                'mysql': 'MySQL', 'postgresql': 'PostgreSQL', 'mongodb': 'MongoDB', 'aws': 'AWS', 
                'docker': 'Docker', 'kubernetes': 'Kubernetes', 'git': 'Git', 'agile': 'Agile', 
                'scrum': 'Scrum', 'excel': 'Excel', 'photoshop': 'Photoshop', 'figma': 'Figma', 
                'ui/ux': 'UI/UX Design'
            }
            
            required_skills_in_job = []
            import re
            for key, val in common_tech_skills.items():
                pattern = r'\b' + re.escape(key) + r'\b'
                if key in ['c++', 'c#']: # Special escape for symbols
                    pattern = re.escape(key)
                if re.search(pattern, job_text):
                    required_skills_in_job.append((key, val))
            
            if required_skills_in_job:
                matches = [val for key, val in required_skills_in_job if key in candidate_skills]
                misses = [val for key, val in required_skills_in_job if key not in candidate_skills]
                
                matching_skills = matches
                missing_skills = misses
                match_score = int((len(matches) / len(required_skills_in_job)) * 100)
            else:
                # If no specific predefined keywords match, check direct intersections
                direct_matches = []
                for skill in candidate_skills:
                    if skill in job_text:
                        direct_matches.append(skill.capitalize())
                if direct_matches:
                    matching_skills = direct_matches
                    match_score = 70
                else:
                    match_score = 0

    cursor.close()
    db.close()

    return render_template(
        'job_details.html', 
        job=job, 
        similar_jobs=similar_jobs, 
        already_applied=already_applied,
        match_score=match_score,
        matching_skills=matching_skills,
        missing_skills=missing_skills
    )


@app.route('/apply/<int:job_id>', methods=['POST'])
def apply_job(job_id):
    """Candidate applies for a job."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        flash('Please log in as a candidate to apply.', 'warning')
        return redirect(url_for('login'))

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "SELECT application_id FROM applications WHERE job_id=%s AND user_id=%s",
            (job_id, session['user_id'])
        )
        if cursor.fetchone():
            flash('You have already applied for this job!', 'info')
        else:
            cursor.execute(
                "INSERT INTO applications (job_id, user_id, status) VALUES (%s, %s, 'New')",
                (job_id, session['user_id'])
            )
            db.commit()
            flash('Application submitted successfully!', 'success')
    except Exception as e:
        print(f"Error applying for job: {e}")
        flash('An error occurred. Please try again.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('job_details', job_id=job_id))


@app.route('/save_job/<int:job_id>', methods=['POST'])
def save_job(job_id):
    """Candidate saves a job for later."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        flash('Please log in as a candidate to save jobs.', 'warning')
        return redirect(url_for('login'))

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT saved_id FROM saved_jobs WHERE job_id=%s AND user_id=%s", (job_id, session['user_id']))
        if cursor.fetchone():
            flash('Job is already saved!', 'info')
        else:
            cursor.execute("INSERT INTO saved_jobs (job_id, user_id) VALUES (%s, %s)", (job_id, session['user_id']))
            db.commit()
            flash('Job saved successfully!', 'success')
    except Exception as e:
        print(f"Error saving job: {e}")
        flash('An error occurred while saving the job.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('job_details', job_id=job_id))


# -------------------------------------------------------------
# ROUTES — CANDIDATE DASHBOARD
# -------------------------------------------------------------

@app.route('/candidate/dashboard')
def candidate_dashboard():
    """Dashboard for candidates."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        flash('Please log in as a candidate to access this page.', 'warning')
        return redirect(url_for('login'))

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT applications.*, jobs.title, jobs.job_id, companies.company_name 
        FROM applications 
        JOIN jobs ON applications.job_id = jobs.job_id 
        JOIN companies ON jobs.company_id = companies.company_id
        WHERE applications.user_id = %s
        ORDER BY applications.applied_at DESC
    """, (session['user_id'],))
    applied_jobs = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) as total FROM applications WHERE user_id = %s", (session['user_id'],))
    total_applied = cursor.fetchone()['total']

    # Fetch candidate profile
    cursor.execute("SELECT * FROM candidate_profiles WHERE user_id = %s", (session['user_id'],))
    profile = cursor.fetchone()

    # Fetch work experience
    cursor.execute(
        "SELECT * FROM work_experience WHERE user_id = %s ORDER BY exp_id DESC",
        (session['user_id'],)
    )
    experiences = cursor.fetchall()

    # Fetch education
    cursor.execute(
        "SELECT * FROM education WHERE user_id = %s ORDER BY edu_id DESC",
        (session['user_id'],)
    )
    educations = cursor.fetchall()

    # Fetch saved jobs
    cursor.execute("""
        SELECT saved_jobs.saved_id, jobs.job_id, jobs.title, jobs.job_type, jobs.location, companies.company_name
        FROM saved_jobs
        JOIN jobs ON saved_jobs.job_id = jobs.job_id
        JOIN companies ON jobs.company_id = companies.company_id
        WHERE saved_jobs.user_id = %s
    """, (session['user_id'],))
    saved_jobs_list = cursor.fetchall()

    # Fetch job alerts
    cursor.execute("SELECT * FROM job_alerts WHERE user_id = %s ORDER BY created_at DESC", (session['user_id'],))
    job_alerts = cursor.fetchall()

    # Fetch candidate interview slots
    cursor.execute("""
        SELECT 
            interview_slots.slot_id,
            interview_slots.interview_time,
            interview_slots.duration_minutes,
            interview_slots.location_details,
            interview_slots.status,
            jobs.title AS job_title,
            companies.company_name
        FROM interview_slots
        JOIN applications ON interview_slots.application_id = applications.application_id
        JOIN jobs ON applications.job_id = jobs.job_id
        JOIN companies ON jobs.company_id = companies.company_id
        WHERE applications.user_id = %s
        ORDER BY interview_slots.interview_time ASC
    """, (session['user_id'],))
    interview_slots = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        'candidate_dashboard.html',
        applied_jobs=applied_jobs,
        total_applied=total_applied,
        profile=profile,
        experiences=experiences,
        educations=educations,
        saved_jobs_list=saved_jobs_list,
        job_alerts=job_alerts,
        interview_slots=interview_slots,
    )


@app.route('/candidate/profile/update', methods=['POST'])
def update_profile():
    """Save or update the candidate's structured profile."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))

    headline = request.form.get('headline', '')
    summary = request.form.get('summary', '')
    skills = request.form.get('skills', '')
    linkedin_url = request.form.get('linkedin_url', '')
    github_url = request.form.get('github_url', '')
    portfolio_url = request.form.get('portfolio_url', '')

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT profile_id FROM candidate_profiles WHERE user_id = %s", (session['user_id'],))
        existing = cursor.fetchone()
        if existing:
            cursor.execute("""
                UPDATE candidate_profiles 
                SET headline=%s, summary=%s, skills=%s, linkedin_url=%s, github_url=%s, portfolio_url=%s
                WHERE user_id=%s
            """, (headline, summary, skills, linkedin_url, github_url, portfolio_url, session['user_id']))
        else:
            cursor.execute("""
                INSERT INTO candidate_profiles (user_id, headline, summary, skills, linkedin_url, github_url, portfolio_url)
                VALUES (%s,%s,%s,%s,%s,%s,%s)
            """, (session['user_id'], headline, summary, skills, linkedin_url, github_url, portfolio_url))
        db.commit()
        flash('Profile updated successfully!', 'success')
    except Exception as e:
        print(f"Error updating profile: {e}")
        flash('Error updating profile.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('candidate_dashboard') + '#profile')


@app.route('/candidate/experience/add', methods=['POST'])
def add_experience():
    """Add a work experience entry."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))

    job_title = request.form.get('job_title', '')
    company = request.form.get('company', '')
    start_date = request.form.get('start_date', '')
    end_date = request.form.get('end_date', '')
    is_current = 1 if request.form.get('is_current') else 0
    description = request.form.get('description', '')

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO work_experience (user_id, job_title, company, start_date, end_date, is_current, description)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, (session['user_id'], job_title, company, start_date, end_date if not is_current else None, is_current, description))
        db.commit()
        flash('Work experience added!', 'success')
    except Exception as e:
        print(f"Error adding experience: {e}")
        flash('Error adding experience.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('candidate_dashboard') + '#profile')


@app.route('/candidate/experience/delete/<int:exp_id>', methods=['POST'])
def delete_experience(exp_id):
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM work_experience WHERE exp_id=%s AND user_id=%s", (exp_id, session['user_id']))
        db.commit()
        flash('Experience deleted.', 'info')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
    return redirect(url_for('candidate_dashboard') + '#profile')


@app.route('/candidate/education/add', methods=['POST'])
def add_education():
    """Add an education entry."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))

    degree = request.form.get('degree', '')
    institution = request.form.get('institution', '')
    field_of_study = request.form.get('field_of_study', '')
    graduation_year = request.form.get('graduation_year', '')

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO education (user_id, degree, institution, field_of_study, graduation_year)
            VALUES (%s,%s,%s,%s,%s)
        """, (session['user_id'], degree, institution, field_of_study, graduation_year))
        db.commit()
        flash('Education added!', 'success')
    except Exception as e:
        print(f"Error adding education: {e}")
        flash('Error adding education.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('candidate_dashboard') + '#profile')


@app.route('/candidate/education/delete/<int:edu_id>', methods=['POST'])
def delete_education(edu_id):
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM education WHERE edu_id=%s AND user_id=%s", (edu_id, session['user_id']))
        db.commit()
        flash('Education deleted.', 'info')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
    return redirect(url_for('candidate_dashboard') + '#profile')


@app.route('/upload_resume', methods=['POST'])
def upload_resume():
    """Candidate uploads their resume PDF/DOCX."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        flash('Please log in as a candidate to upload resume.', 'warning')
        return redirect(url_for('login'))

    if 'resume' not in request.files:
        flash('No file part', 'danger')
        return redirect(url_for('candidate_dashboard'))

    file = request.files['resume']
    if file.filename == '':
        flash('No selected file', 'danger')
        return redirect(url_for('candidate_dashboard'))

    if file and allowed_file(file.filename):
        filename = f"resume_user_{session['user_id']}_{file.filename}"
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Save filename to candidate profile
        try:
            db = get_db_connection()
            cursor = db.cursor()
            cursor.execute("SELECT profile_id FROM candidate_profiles WHERE user_id=%s", (session['user_id'],))
            if cursor.fetchone():
                cursor.execute(
                    "UPDATE candidate_profiles SET resume_filename=%s WHERE user_id=%s",
                    (filename, session['user_id'])
                )
            else:
                cursor.execute(
                    "INSERT INTO candidate_profiles (user_id, resume_filename) VALUES (%s,%s)",
                    (session['user_id'], filename)
                )
            db.commit()
        finally:
            if 'cursor' in locals(): cursor.close()
            if 'db' in locals(): db.close()

        flash('Resume uploaded successfully!', 'success')
    else:
        flash('Only PDF, DOC, and DOCX files are allowed.', 'danger')

    return redirect(url_for('candidate_dashboard'))


@app.route('/uploads/<filename>')
def download_resume(filename):
    """Serve uploaded resume files (for recruiter download)."""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)


# -------------------------------------------------------------
# ROUTES — JOB ALERTS
# -------------------------------------------------------------

@app.route('/candidate/alerts/add', methods=['POST'])
def add_job_alert():
    """Candidate saves a job alert subscription."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))

    keywords = request.form.get('keywords', '')
    location = request.form.get('alert_location', '')
    job_type = request.form.get('alert_job_type', '')
    experience_level = request.form.get('alert_experience_level', '')
    work_model = request.form.get('alert_work_model', '')
    frequency = request.form.get('frequency', 'Weekly')

    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO job_alerts (user_id, keywords, location, job_type, experience_level, work_model, frequency)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, (session['user_id'], keywords, location, job_type, experience_level, work_model, frequency))
        db.commit()
        flash('Job alert created! You will receive email notifications.', 'success')
    except Exception as e:
        print(f"Error creating alert: {e}")
        flash('Error creating job alert.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    return redirect(url_for('candidate_dashboard') + '#alerts')


@app.route('/candidate/alerts/delete/<int:alert_id>', methods=['POST'])
def delete_job_alert(alert_id):
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("DELETE FROM job_alerts WHERE alert_id=%s AND user_id=%s", (alert_id, session['user_id']))
        db.commit()
        flash('Job alert removed.', 'info')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
    return redirect(url_for('candidate_dashboard') + '#alerts')


# -------------------------------------------------------------
# ROUTES — RECRUITER DASHBOARD
# -------------------------------------------------------------

@app.route('/recruiter/dashboard')
def recruiter_dashboard():
    """Dashboard for recruiters."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        flash('Please log in as a recruiter to access this page.', 'warning')
        return redirect(url_for('login'))

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
        SELECT jobs.*, COUNT(applications.application_id) as app_count 
        FROM jobs 
        LEFT JOIN applications ON jobs.job_id = applications.job_id
        WHERE jobs.recruiter_id = %s
        GROUP BY jobs.job_id
        ORDER BY jobs.job_id DESC
    """, (session['user_id'],))
    posted_jobs = cursor.fetchall()

    total_jobs = len(posted_jobs)

    cursor.execute("""
        SELECT COUNT(applications.application_id) as total_applicants 
        FROM applications 
        JOIN jobs ON applications.job_id = jobs.job_id 
        WHERE jobs.recruiter_id = %s
    """, (session['user_id'],))
    result = cursor.fetchone()
    total_applicants = result['total_applicants'] if result else 0

    cursor.close()
    db.close()

    return render_template(
        'recruiter_dashboard.html',
        posted_jobs=posted_jobs,
        total_jobs=total_jobs,
        total_applicants=total_applicants
    )


@app.route('/recruiter/job/<int:job_id>/applicants')
def view_applicants(job_id):
    """Recruiter views all applicants for a specific job, with optional filtering."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        flash('Access denied.', 'warning')
        return redirect(url_for('login'))

    filter_skills = request.args.get('skills', '')

    db = get_db_connection()
    cursor = db.cursor()

    # Verify the recruiter owns this job
    cursor.execute("SELECT * FROM jobs WHERE job_id=%s AND recruiter_id=%s", (job_id, session['user_id']))
    job = cursor.fetchone()
    if not job:
        flash('Job not found or access denied.', 'danger')
        cursor.close()
        db.close()
        return redirect(url_for('recruiter_dashboard'))

    # Fetch applicants with their profile data
    query = """
        SELECT 
            applications.application_id,
            applications.applied_at,
            applications.status,
            users.user_id,
            users.fullname,
            users.email,
            candidate_profiles.headline,
            candidate_profiles.skills,
            candidate_profiles.resume_filename,
            candidate_profiles.linkedin_url,
            candidate_profiles.github_url,
            (SELECT COUNT(*) FROM interview_slots WHERE interview_slots.application_id = applications.application_id AND interview_slots.status = 'suggested') AS suggested_slots_count,
            (SELECT interview_time FROM interview_slots WHERE interview_slots.application_id = applications.application_id AND interview_slots.status = 'accepted' LIMIT 1) AS accepted_slot_time
        FROM applications
        JOIN users ON applications.user_id = users.user_id
        LEFT JOIN candidate_profiles ON users.user_id = candidate_profiles.user_id
        WHERE applications.job_id = %s
    """
    params = [job_id]

    if filter_skills:
        query += " AND candidate_profiles.skills LIKE %s"
        params.append('%' + filter_skills + '%')

    query += " ORDER BY applications.applied_at DESC"

    cursor.execute(query, tuple(params))
    applicants = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template('applicants.html', job=job, applicants=applicants, filter_skills=filter_skills)


@app.route('/recruiter/application/<int:application_id>/status', methods=['POST'])
def update_application_status(application_id):
    """Recruiter updates the status of an application."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        return redirect(url_for('login'))

    new_status = request.form.get('status')
    valid_statuses = ['New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected']
    if new_status not in valid_statuses:
        flash('Invalid status.', 'danger')
        return redirect(url_for('recruiter_dashboard'))

    try:
        db = get_db_connection()
        cursor = db.cursor()
        # Ensure the application belongs to one of this recruiter's jobs
        cursor.execute("""
            UPDATE applications 
            SET status=%s 
            WHERE application_id=%s 
              AND job_id IN (SELECT job_id FROM jobs WHERE recruiter_id=%s)
        """, (new_status, application_id, session['user_id']))
        db.commit()

        # Get job_id to redirect back to the applicants page
        cursor.execute("SELECT job_id FROM applications WHERE application_id=%s", (application_id,))
        row = cursor.fetchone()
        job_id = row['job_id'] if row else None

        flash(f'Application status updated to "{new_status}".', 'success')
    except Exception as e:
        print(f"Error updating status: {e}")
        flash('Error updating status.', 'danger')
        job_id = None
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()

    if job_id:
        return redirect(url_for('view_applicants', job_id=job_id))
    return redirect(url_for('recruiter_dashboard'))


@app.route('/post_job', methods=['POST'])
def post_job():
    """Recruiter posts a new job."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        flash('Please log in as a recruiter to post jobs.', 'warning')
        return redirect(url_for('login'))

    title = request.form.get('title')
    job_type = request.form.get('job_type')
    location = request.form.get('location')
    salary_min = request.form.get('salary_min', '')
    salary_max = request.form.get('salary_max', '')
    description = request.form.get('description')
    experience_level = request.form.get('experience_level', 'Mid')
    work_model = request.form.get('work_model', 'On-site')

    if not title or not job_type or not location or not description:
        flash('Please fill out all required fields.', 'danger')
        return redirect(url_for('recruiter_dashboard'))

    salary = ""
    if salary_min and salary_max:
        salary = f"${salary_min} - ${salary_max}"
    elif salary_min:
        salary = f"${salary_min}+"
    elif salary_max:
        salary = f"Up to ${salary_max}"

    try:
        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute("SELECT company_id FROM companies LIMIT 1")
        company = cursor.fetchone()

        if company:
            company_id = company['company_id']
        else:
            cursor.execute("""
                INSERT INTO companies (company_name, location, description) 
                VALUES ('Default Company', 'Headquarters', 'Default company.')
            """)
            db.commit()
            company_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO jobs (recruiter_id, company_id, title, job_type, location, salary, skills_required, experience_level, work_model) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (session['user_id'], company_id, title, job_type, location, salary, description, experience_level, work_model))
        db.commit()
        flash('Job posted successfully!', 'success')
    except Exception as e:
        print(f"Database error while posting job: {e}")
        if 'db' in locals() and db.open:
            db.rollback()
        flash(f'An error occurred while posting the job: {e}', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals() and db.open: db.close()

    return redirect(url_for('recruiter_dashboard'))


@app.route('/delete_job/<int:job_id>', methods=['POST'])
def delete_job(job_id):
    """Recruiter removes a job posting."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        return redirect(url_for('login'))

    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM applications WHERE job_id=%s", (job_id,))
    cursor.execute("DELETE FROM saved_jobs WHERE job_id=%s", (job_id,))
    cursor.execute("DELETE FROM jobs WHERE job_id=%s AND recruiter_id=%s", (job_id, session['user_id']))
    db.commit()
    cursor.close()
    db.close()

    flash('Job deleted successfully!', 'success')
    return redirect(url_for('recruiter_dashboard'))


# -------------------------------------------------------------
# ROUTES — INTERVIEW SCHEDULER (CALENDAR)
# -------------------------------------------------------------

@app.route('/recruiter/application/<int:application_id>/schedule', methods=['GET'])
def schedule_interview_page(application_id):
    """Page for recruiters to suggest interview slots for an application."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        flash('Access denied.', 'warning')
        return redirect(url_for('login'))
    
    db = get_db_connection()
    cursor = db.cursor()
    
    # Fetch the application, candidate info, and job title
    cursor.execute("""
        SELECT 
            applications.application_id, 
            applications.status,
            applications.job_id,
            users.fullname AS candidate_name,
            jobs.title AS job_title
        FROM applications
        JOIN users ON applications.user_id = users.user_id
        JOIN jobs ON applications.job_id = jobs.job_id
        WHERE applications.application_id = %s AND jobs.recruiter_id = %s
    """, (application_id, session['user_id']))
    application = cursor.fetchone()
    
    if not application:
        flash('Application not found or access denied.', 'danger')
        cursor.close()
        db.close()
        return redirect(url_for('recruiter_dashboard'))
    
    # Fetch current suggested/accepted interview slots for this application
    cursor.execute("""
        SELECT * FROM interview_slots 
        WHERE application_id = %s 
        ORDER BY interview_time ASC
    """, (application_id,))
    slots = cursor.fetchall()
    
    cursor.close()
    db.close()
    
    return render_template('schedule_interview.html', application=application, slots=slots)


@app.route('/recruiter/application/<int:application_id>/schedule/add', methods=['POST'])
def add_interview_slot(application_id):
    """Recruiter proposes a new interview slot."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        return redirect(url_for('login'))
    
    interview_time = request.form.get('interview_time')
    duration_minutes = request.form.get('duration_minutes', 45, type=int)
    location_details = request.form.get('location_details', 'Online Meeting')
    
    if not interview_time:
        flash('Please provide an interview date and time.', 'danger')
        return redirect(url_for('schedule_interview_page', application_id=application_id))
    
    try:
        db = get_db_connection()
        cursor = db.cursor()
        
        # Ensure recruiter owns the job associated with this application
        cursor.execute("""
            SELECT jobs.job_id FROM applications
            JOIN jobs ON applications.job_id = jobs.job_id
            WHERE applications.application_id = %s AND jobs.recruiter_id = %s
        """, (application_id, session['user_id']))
        app_ok = cursor.fetchone()
        
        if not app_ok:
            flash('Access denied.', 'danger')
        else:
            # Replace local datetime-local 'T' separator to space for standard SQL compatibility
            formatted_time = interview_time.replace('T', ' ')
            
            cursor.execute("""
                INSERT INTO interview_slots (application_id, interview_time, duration_minutes, location_details, status)
                VALUES (%s, %s, %s, %s, 'suggested')
            """, (application_id, formatted_time, duration_minutes, location_details))
            db.commit()
            flash('Interview slot suggested successfully!', 'success')
    except Exception as e:
        print(f"Error adding interview slot: {e}")
        flash('Error adding interview slot.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
    
    return redirect(url_for('schedule_interview_page', application_id=application_id))


@app.route('/recruiter/slot/<int:slot_id>/delete', methods=['POST'])
def delete_interview_slot(slot_id):
    """Recruiter deletes a slot suggestion."""
    if 'user_id' not in session or session.get('role') != 'recruiter':
        return redirect(url_for('login'))
    
    try:
        db = get_db_connection()
        cursor = db.cursor()
        
        # Check slot exists and belongs to this recruiter
        cursor.execute("""
            SELECT interview_slots.application_id FROM interview_slots
            JOIN applications ON interview_slots.application_id = applications.application_id
            JOIN jobs ON applications.job_id = jobs.job_id
            WHERE interview_slots.slot_id = %s AND jobs.recruiter_id = %s
        """, (slot_id, session['user_id']))
        row = cursor.fetchone()
        
        if not row:
            flash('Slot not found or access denied.', 'danger')
            application_id = None
        else:
            application_id = row['application_id']
            cursor.execute("DELETE FROM interview_slots WHERE slot_id = %s", (slot_id,))
            db.commit()
            flash('Interview slot removed successfully.', 'info')
    except Exception as e:
        print(f"Error deleting slot: {e}")
        flash('Error removing slot.', 'danger')
        application_id = None
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
    
    if application_id:
        return redirect(url_for('schedule_interview_page', application_id=application_id))
    return redirect(url_for('recruiter_dashboard'))


@app.route('/candidate/slot/<int:slot_id>/accept', methods=['POST'])
def accept_interview_slot(slot_id):
    """Candidate accepts one of the proposed interview slots."""
    if 'user_id' not in session or session.get('role') != 'candidate':
        return redirect(url_for('login'))
    
    try:
        db = get_db_connection()
        cursor = db.cursor()
        
        # Ensure the slot is proposed for an application belonging to the candidate
        cursor.execute("""
            SELECT interview_slots.application_id, applications.user_id FROM interview_slots
            JOIN applications ON interview_slots.application_id = applications.application_id
            WHERE interview_slots.slot_id = %s AND applications.user_id = %s
        """, (slot_id, session['user_id']))
        slot_ok = cursor.fetchone()
        
        if not slot_ok:
            flash('Slot not found or access denied.', 'danger')
        else:
            application_id = slot_ok['application_id']
            
            # 1. Update accepted slot
            cursor.execute("""
                UPDATE interview_slots 
                SET status = 'accepted' 
                WHERE slot_id = %s
            """, (slot_id,))
            
            # 2. Delete all other slots for this application
            cursor.execute("""
                DELETE FROM interview_slots 
                WHERE application_id = %s AND slot_id != %s
            """, (application_id, slot_id))
            
            # 3. Update application status to 'Interviewing'
            cursor.execute("""
                UPDATE applications 
                SET status = 'Interviewing' 
                WHERE application_id = %s
            """, (application_id,))
            
            db.commit()
            flash('Interview slot accepted! You can now download the calendar invite.', 'success')
    except Exception as e:
        print(f"Error accepting slot: {e}")
        flash('An error occurred while accepting the interview.', 'danger')
    finally:
        if 'cursor' in locals(): cursor.close()
        if 'db' in locals(): db.close()
        
    return redirect(url_for('candidate_dashboard'))


@app.route('/download_invite/<int:slot_id>', methods=['GET'])
def download_invite(slot_id):
    """Generates and downloads standard iCalendar (.ics) file for an accepted slot."""
    if 'user_id' not in session:
        flash('Authentication required.', 'warning')
        return redirect(url_for('login'))
    
    db = get_db_connection()
    cursor = db.cursor()
    
    # Fetch the slot details, making sure the user has access
    cursor.execute("""
        SELECT 
            interview_slots.slot_id,
            interview_slots.interview_time,
            interview_slots.duration_minutes,
            interview_slots.location_details,
            interview_slots.status,
            applications.user_id AS candidate_user_id,
            users.fullname AS candidate_name,
            jobs.title AS job_title,
            jobs.recruiter_id AS recruiter_user_id,
            companies.company_name
        FROM interview_slots
        JOIN applications ON interview_slots.application_id = applications.application_id
        JOIN users ON applications.user_id = users.user_id
        JOIN jobs ON applications.job_id = jobs.job_id
        JOIN companies ON jobs.company_id = companies.company_id
        WHERE interview_slots.slot_id = %s AND (applications.user_id = %s OR jobs.recruiter_id = %s)
    """, (slot_id, session['user_id'], session['user_id']))
    slot = cursor.fetchone()
    
    cursor.close()
    db.close()
    
    if not slot or slot['status'] != 'accepted':
        flash('Calendar invite not found, not accepted, or access denied.', 'danger')
        if session.get('role') == 'recruiter':
            return redirect(url_for('recruiter_dashboard'))
        return redirect(url_for('candidate_dashboard'))
    
    # Parse date and times
    from datetime import datetime, timedelta
    dt_start = slot['interview_time']
    if isinstance(dt_start, str):
        dt_start = datetime.strptime(dt_start, '%Y-%m-%d %H:%M:%S')
    
    dt_end = dt_start + timedelta(minutes=slot['duration_minutes'])
    
    # Format dates for .ics: YYYYMMDDTHHMMSS
    dtstamp = datetime.now().strftime('%Y%m%dT%H%M%S')
    tstart = dt_start.strftime('%Y%m%dT%H%M%S')
    tend = dt_end.strftime('%Y%m%dT%H%M%S')
    
    summary = f"Interview: {slot['job_title']} at {slot['company_name']}"
    description = f"Interview details:\\nRole: {slot['job_title']}\\nCompany: {slot['company_name']}\\nCandidate: {slot['candidate_name']}\\nDuration: {slot['duration_minutes']} minutes\\nLocation: {slot['location_details']}"
    location = slot['location_details']
    
    ics_content = f"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Job Portal//Interview Scheduler//EN
CALSCALE:GREGORIAN
METHOD:PUBLISH
BEGIN:VEVENT
UID:slot_{slot['slot_id']}@jobportal.com
DTSTAMP:{dtstamp}
DTSTART:{tstart}
DTEND:{tend}
SUMMARY:{summary}
DESCRIPTION:{description}
LOCATION:{location}
STATUS:CONFIRMED
SEQUENCE:0
TRANSP:OPAQUE
END:VEVENT
END:VCALENDAR"""
    
    from flask import Response
    response = Response(ics_content, mimetype='text/calendar')
    filename = f"interview_invite_{slot['slot_id']}.ics"
    response.headers['Content-Disposition'] = f'attachment; filename={filename}'
    return response


if __name__ == '__main__':
    app.run(debug=True, port=5000)