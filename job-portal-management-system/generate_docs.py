import os
import sys

def create_markdown_and_docx():
    print("Initializing document content...")
    
    # ---------------------------------------------------------------------------
    # DOCUMENT TEXT CONTENT
    # ---------------------------------------------------------------------------
    
    title_page = {
        "title": "JOB PORTAL MANAGEMENT SYSTEM",
        "subtitle": "A Comprehensive Technical Documentation and Project Report",
        "submitted_by": "Submitted by:\n[Your Name]\nRoll No: [Your Roll Number]\nDegree: Bachelor of Technology / Computer Application",
        "submitted_to": "Submitted to:\nDepartment of Computer Science & Engineering\n[University/College Name]",
        "date": "May 2026"
    }

    sec1_overview = (
        "In the modern digital era, the landscape of recruitment and job seeking has shifted "
        "dramatically from traditional print classifieds to dynamic, web-based systems. The Job Portal "
        "Management System is a state-of-the-art web application designed to bridge the gap between "
        "prospective job seekers (candidates) and employers (recruiters). Built using the robust Python-Flask "
        "web framework and a MySQL relational database backend, this platform provides an interactive ecosystem "
        "where recruiters can post employment opportunities and manage applicants, while candidates can construct "
        "comprehensive professional profiles, search for jobs using granular criteria, upload digital resumes, "
        "track their applications, and calculate their qualification match scores in real time.\n\n"
        "The system enforces strict role segregation. Candidates are provided with an intuitive portal centered "
        "around self-promotion, career tracking, and personalized notifications. Recruiter accounts are centered "
        "on administrative dashboards, applicant tracking pipelines, and job lifecycle management. By automating "
        "these processes, the Job Portal Management System eliminates clerical overhead, reduces time-to-hire, "
        "and improves the efficiency of talent acquisition."
    )

    sec2_problem = (
        "Traditional recruitment processes suffer from significant inefficiencies, fragmented workflows, "
        "and high administrative costs. The primary challenges in the current domain include:\n\n"
        "1. Manual Screening Fatigue: Recruiters are forced to manually sift through hundreds of unstructured resumes "
        "submitted via email, leading to errors, cognitive fatigue, and extended hiring timelines.\n"
        "2. Absence of Direct Skill-Matching: Job seekers frequently apply for roles without understanding how well "
        "their skills align with the requirements. Similarly, recruiters lack a visual, instant mechanism to filter "
        "candidates based on exact skill sets.\n"
        "3. Profile Fragmentation: Candidates are forced to store work experience, education history, and actual resumes "
        "in disjointed environments, preventing a consolidated view of their profile.\n"
        "4. Inflexible Filtering: Existing search mechanisms on basic platforms lack multi-faceted search criteria "
        "(e.g., matching job types, experience levels, and work models simultaneously).\n"
        "5. Poor Status Tracking: Applicants are often left in the dark regarding their application progress, leading "
        "to a poor candidate experience."
    )

    sec3_objectives = (
        "The primary objectives of the Job Portal Management System are:\n\n"
        "1. To develop a centralized, secure web-based platform with distinct portals for job seekers and recruiters.\n"
        "2. To automate candidate profile building by providing structured data logs for work experience, education history, "
        "and direct resume document uploads.\n"
        "3. To implement a dynamic, keyword-based Skill Match Score algorithm that compares a candidate's listed skills "
        "with job requirements in real-time when viewing job details.\n"
        "4. To offer advanced search and multi-tiered filtering capabilities (location, job type, work model, experience level) "
        "to refine search results accurately.\n"
        "5. To streamline the applicant review pipeline for recruiters by providing built-in status updates "
        "(e.g., 'New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected') and interactive applicant skill-filtering."
    )

    sec4_features = {
        "candidate": [
            "User Authentication: Secure registration and login with role identification.",
            "Dynamic Profile Builder: Add professional headlines, summaries, and comma-separated technical skills.",
            "Work Experience Tracker: Track previous employers, job titles, start/end dates, current employment status, and descriptions.",
            "Education Log: Record academic degrees, institutions, fields of study, and graduation years.",
            "Resume Upload Portal: Upload resumes in PDF, DOC, or DOCX formats with secure storage on the server.",
            "Multi-faceted Job Search: Search by keywords/skills, location, job types (Full-time, Part-time, Contract, Internship), experience levels (Entry, Mid, Senior), and work models (On-site, Remote, Hybrid).",
            "Skill-Match Scorecard: A dynamic widget in the job details page displaying matching skills, missing skills, and a percentage-based match score.",
            "Saved Jobs Locker: Save specific job postings for future review and application.",
            "Job Alerts Subscriptions: Setup custom alerts with filters (keywords, location, frequency) to subscribe to matching opportunities."
        ],
        "recruiter": [
            "Company Directory Assignment: Automated registration within the employer's organization database.",
            "Job Lifecycle Management: Post, edit, and delete job listings, specifying job type, experience level, work model, and salary ranges.",
            "Comprehensive Applicant Tracker: View a complete list of job seekers who applied to a specific job posting.",
            "Applicant Skill Filtering: Sift through applicant lists using specialized keyword queries matching candidate profile skills.",
            "Interactive Resume Review: Instantly download candidate resumes directly from the recruiter dashboard.",
            "Pipeline Status Updates: Advance or reject applicants through structured dropdown actions (New -> Reviewed -> Interviewing -> Offered/Rejected)."
        ]
    }

    sec5_tech = [
        ("Python 3.x", "The core programming language chosen for its readability, clean syntax, and rich ecosystem of web frameworks and database connectors."),
        ("Flask (>=3.0.0)", "A lightweight Web Server Gateway Interface (WSGI) microframework in Python. Chosen for its simplicity, extensibility, and ease of routing/session management without unnecessary boilerplate."),
        ("Jinja2 Templates", "The default templating engine for Flask. It dynamically compiles backend Python variables and control structures directly into modern HTML files on the server side."),
        ("MySQL Server", "A robust, scalable Relational Database Management System (RDBMS) utilized to persist tabular data across 9 interconnected relational tables."),
        ("PyMySQL Connector", "A pure-Python MySQL client library that allows the Flask application to execute SQL queries, execute transactions, and fetch dictionary-mapped database records."),
        ("Werkzeug", "A comprehensive WSGI web application library. The system uses it for secure session key cryptographic signing and secure file upload handling."),
        ("Bootstrap 5 & CSS3", "Modern user interface styling framework combined with custom Vanilla CSS for visual appeal, glassmorphic dashboards, and responsive layouts."),
        ("python-dotenv", "Enables the secure reading of application configurations and environment variables from a localized environment file.")
    ]

    sec6_arch = (
        "The Job Portal Management System is engineered using the Model-View-Controller (MVC) "
        "architectural pattern, providing a clean separation of concerns:\n\n"
        "1. Model: Implemented through SQL schemas defined in `database.py`. The database represents the system's "
        "data models and constraints. PyMySQL acts as the abstraction layer to query and manipulate this state.\n"
        "2. View: Comprises interactive Jinja2 HTML templates styled with CSS3/Bootstrap 5. Views receive context "
        "from the controller and render data dynamically for the client's browser.\n"
        "3. Controller: Structured within `app.py`. Flask routes handle incoming HTTP requests (GET/POST), parse "
        "session details, execute business logic (such as checking skill matches and saving uploads), invoke database "
        "queries, and return appropriate views or redirection links.\n\n"
        "The operational lifecycle of the system operates as a classic Client-Server Request-Response architecture:\n"
        "  - The user triggers an action (e.g., clicking 'Apply') which sends an HTTP POST request to the server.\n"
        "  - The Flask controller intercepts the request, verifies authentication in the active cookie-based session, "
        "and runs the database transactions.\n"
        "  - MySQL executes the changes under relational integrity and returns the query result.\n"
        "  - The controller flashes a feedback message and renders the updated template back to the client web browser."
    )

    sec7_modules = [
        ("Authentication & Session Module", 
         "Handles secure user registration, password processing, and login. Users select a role ('candidate' or 'recruiter') which is written to the database. Upon login, Flask uses encrypted Werkzeug cookies to save `user_id`, `role`, and `name` in the active browser session. Role-based middleware logic blocks recruiters from opening candidate dashboards, and vice-versa, redirecting unauthorized requests."),
        ("Job Posting & Discovery Module", 
         "Manages the lifecycle of employment listings. Recruiters can post jobs by defining fields (title, type, salary range, description, experience level, and work model). The search engine uses SQL queries parameterized with wildcard operators (`LIKE %search%`) and logical filters (`IN (...)`) to search through posted listings dynamically, preventing SQL injection."),
        ("Candidate Profile & Resume Locker Module", 
         "Allows candidates to create professional profiles. The system features separate relational tables for Work Experience and Education history, enabling candidates to add or delete multiple entries. The resume uploader secures filenames using cryptographic user-id tags, stores documents in a dedicated `uploads/` directory, and serves files securely using Flask's `send_from_directory` to prevent directory traversal attacks."),
        ("Application Pipeline Module", 
         "Facilitates the job application process. When a candidate clicks 'Apply', a record is added to the `applications` table with a default status of 'New'. Recruiters view these applications, filter them by skill keywords, download resumes, and update statuses ('Reviewed', 'Interviewing', 'Offered', 'Rejected'). status changes are immediately updated on the candidate's dashboard."),
        ("Dynamic Skill-Match Engine Module", 
         "When a candidate views a job's details, the controller fetches the candidate's profile skills and searches the job's title and description for matching keywords using a compiled dictionary of technical terms. The match score is dynamically calculated as: (Number of Matches / Total Required Skills) * 100. It separates matching and missing skills, helping candidates understand their suitability."),
        ("Job Alerts Subscriptions Module", 
         "Enables candidates to save career search parameters as active alerts. Candidates define keywords, locations, job types, and preferred check frequencies. These alert configurations are stored in the database, allowing automated background tasks to identify new matching jobs based on subscriber preferences.")
    ]

    # Database details
    db_tables = [
        {
            "name": "users",
            "desc": "Stores account credentials, profile roles, and registration timestamps.",
            "cols": [
                ("user_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for each user account."),
                ("fullname", "VARCHAR(100)", "NOT NULL", "The legal name of the user."),
                ("email", "VARCHAR(100)", "UNIQUE, NOT NULL", "Email address used as username credentials."),
                ("password", "VARCHAR(255)", "NOT NULL", "Hashed password for login security."),
                ("role", "ENUM('candidate', 'recruiter')", "NOT NULL", "Role defining system access permissions."),
                ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp of account registration.")
            ]
        },
        {
            "name": "companies",
            "desc": "Stores detailed organization profiles for job postings.",
            "cols": [
                ("company_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for each company entry."),
                ("company_name", "VARCHAR(200)", "NOT NULL", "Official name of the employing company."),
                ("location", "VARCHAR(100)", "NULL", "Headquarters or primary office location."),
                ("description", "TEXT", "NULL", "Detailed narrative of company business and values.")
            ]
        },
        {
            "name": "jobs",
            "desc": "Contains detailed employment listings published by recruiters.",
            "cols": [
                ("job_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for the job listing."),
                ("recruiter_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the recruiter who posted the job."),
                ("company_id", "INT", "FOREIGN KEY -> companies(company_id)", "Link to the employing organization."),
                ("title", "VARCHAR(200)", "NOT NULL", "Official title of the position (e.g. Software Engineer)."),
                ("job_type", "VARCHAR(50)", "NOT NULL", "Employment contract type (e.g. Full-time, Part-time)."),
                ("location", "VARCHAR(100)", "NOT NULL", "City, State or Country of employment."),
                ("salary", "VARCHAR(100)", "NULL", "Textual salary range descriptor (e.g. $80k - $100k)."),
                ("skills_required", "TEXT", "NULL", "Detailed text of skills, responsibilities, and criteria."),
                ("experience_level", "ENUM('Entry', 'Mid', 'Senior')", "DEFAULT 'Mid'", "Target career level."),
                ("work_model", "ENUM('On-site', 'Remote', 'Hybrid')", "DEFAULT 'On-site'", "Workplace model configuration."),
                ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp of job publication.")
            ]
        },
        {
            "name": "applications",
            "desc": "Tracks job applications submitted by candidates and recruiter evaluations.",
            "cols": [
                ("application_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for each application transaction."),
                ("job_id", "INT", "FOREIGN KEY -> jobs(job_id)", "Link to the applied position."),
                ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the candidate applicant."),
                ("status", "ENUM('New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected')", "DEFAULT 'New'", "Current state of evaluation in hiring pipeline."),
                ("applied_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp when candidate clicked apply.")
            ]
        },
        {
            "name": "saved_jobs",
            "desc": "Bookmarks specific listings saved by candidates for later review.",
            "cols": [
                ("saved_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for the bookmark record."),
                ("job_id", "INT", "FOREIGN KEY -> jobs(job_id)", "Link to the bookmarked job."),
                ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the candidate user.")
            ]
        },
        {
            "name": "candidate_profiles",
            "desc": "Stores structured candidate profile overviews and online links.",
            "cols": [
                ("profile_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique profile identifier."),
                ("user_id", "INT", "UNIQUE, FOREIGN KEY -> users(user_id)", "Link to the owner candidate account."),
                ("headline", "VARCHAR(200)", "NULL", "Professional tagline (e.g. Frontend Specialist)."),
                ("summary", "TEXT", "NULL", "Personal professional summary statement."),
                ("skills", "TEXT", "NULL", "Comma-separated text of professional keywords/skills."),
                ("linkedin_url", "VARCHAR(300)", "NULL", "Web link to LinkedIn professional profile."),
                ("github_url", "VARCHAR(300)", "NULL", "Web link to GitHub software repository."),
                ("portfolio_url", "VARCHAR(300)", "NULL", "Web link to personal portfolio website."),
                ("resume_filename", "VARCHAR(300)", "NULL", "Stored filename of uploaded resume document."),
                ("updated_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp of last modification.")
            ]
        },
        {
            "name": "work_experience",
            "desc": "Stores historical employment positions held by candidates.",
            "cols": [
                ("exp_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for the work entry."),
                ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the candidate account."),
                ("job_title", "VARCHAR(200)", "NOT NULL", "Title held (e.g. Systems Analyst)."),
                ("company", "VARCHAR(200)", "NOT NULL", "Employing firm name."),
                ("start_date", "VARCHAR(20)", "NULL", "Starting date (e.g. Oct 2023)."),
                ("end_date", "VARCHAR(20)", "NULL", "Ending date or NULL if current job."),
                ("is_current", "TINYINT(1)", "DEFAULT 0", "Boolean flag representing if this is active job (1 = Yes, 0 = No)."),
                ("description", "TEXT", "NULL", "Detailed narrative of achievements and duties.")
            ]
        },
        {
            "name": "education",
            "desc": "Stores candidate academic history records.",
            "cols": [
                ("edu_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for education entry."),
                ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the candidate account."),
                ("degree", "VARCHAR(200)", "NOT NULL", "Degree earned (e.g. M.Tech, B.Sc)."),
                ("institution", "VARCHAR(200)", "NOT NULL", "Name of university, institute, or school."),
                ("graduation_year", "VARCHAR(10)", "NULL", "Graduation year."),
                ("field_of_study", "VARCHAR(200)", "NULL", "Domain specialty (e.g. Computer Science).")
            ]
        },
        {
            "name": "job_alerts",
            "desc": "Stores configured criteria for automatic email subscription matching.",
            "cols": [
                ("alert_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier for the subscription alert."),
                ("user_id", "INT", "FOREIGN KEY -> users(user_id)", "Link to the candidate user."),
                ("keywords", "VARCHAR(200)", "NULL", "Keywords representing target positions."),
                ("location", "VARCHAR(100)", "NULL", "Target location to match."),
                ("job_type", "VARCHAR(50)", "NULL", "Preferred job types."),
                ("experience_level", "VARCHAR(50)", "NULL", "Preferred experience level filter."),
                ("work_model", "VARCHAR(50)", "NULL", "Preferred work model."),
                ("frequency", "ENUM('Daily', 'Weekly')", "DEFAULT 'Weekly'", "Delivery frequency."),
                ("is_active", "TINYINT(1)", "DEFAULT 1", "Flag representing if active (1 = Yes, 0 = No)."),
                ("created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp of subscription creation.")
            ]
        }
    ]

    sec9_workflows = (
        "Candidate Lifecycle Workflow:\n"
        "--------------------------------------------------------------------------------\n"
        "[Register Account] -> [Auto-Create Empty Profile] -> [Add Education & Experience]\n"
        "                                                              |\n"
        "                                                              v\n"
        "[Upload Resume (PDF/DOC)] <-------------------- [Build Core Skills List]\n"
        "         | \n"
        "         v\n"
        "[Search Jobs with Advanced Filters] -> [View Job Details & Dynamic Match Score]\n"
        "                                                              |\n"
        "                     +----------------------------------------+--------------------+\n"
        "                     |                                                             |\n"
        "                     v                                                             v\n"
        "             [Bookmark / Save Job]                                         [Apply for Position]\n"
        "                                                                                   |\n"
        "                                                                                   v\n"
        "                                                                       [Track Pipeline Status]\n\n\n"
        "Recruiter Lifecycle Workflow:\n"
        "--------------------------------------------------------------------------------\n"
        "[Register Account] -> [Establish Corporate Profile] -> [Post Job Openings]\n"
        "                                                                |\n"
        "                                                                v\n"
        "[Review Job Dashboard] <------------------------------- [Job Appears Publicly]\n"
        "         | \n"
        "         v\n"
        "[Click 'View Applicants'] -> [Apply Keyword-Based Skill Filtering]\n"
        "                                        |\n"
        "                                        v\n"
        "[Download Resume Document] -> [Change Status (e.g., Interviewing -> Offered / Rejected)]"
    )

    api_routes = [
        # Public
        ("/", "GET", "Public", "None", "Home page displaying a dynamic hero banner, core search bar, and 6 recently posted featured jobs."),
        ("/login", "GET, POST", "Public", "None", "Handles credential validation. GET renders login page. POST queries database and establishes session variables ('user_id', 'role', 'name'). Redirects based on role."),
        ("/register", "GET, POST", "Public", "None", "Processes new user registrations. Prevents duplicate emails. POST auto-creates an empty entry in candidate_profiles for candidate roles. Logs user in and redirects."),
        ("/logout", "GET", "Public", "Active Session", "Clears all cookie session dictionary variables and redirects to public home page with a flashed sign-out message."),
        ("/jobs", "GET", "Public", "None", "Primary search and filtering hub. Accepts URL arguments (`search`, `location`, multi-select `job_type`, `experience_level`, `work_model`). Executes dynamic SQL parameterized querying."),
        ("/job/<int:job_id>", "GET", "Public", "Optional Session", "Detailed description of a specific listing. Shows 3 similar listings. For logged-in candidates, dynamically calculates skill-matching matrix and flags if already applied."),
        ("/uploads/<filename>", "GET", "Authenticated", "Active Session", "Serves resume documents from secure server storage. Used by recruiters to download candidate resume attachments."),
        
        # Candidate
        ("/apply/<int:job_id>", "POST", "Candidate", "Candidate Session", "Saves a new job application record in the database with status 'New', checking for existing applications first."),
        ("/save_job/<int:job_id>", "POST", "Candidate", "Candidate Session", "Bookmarks a job posting for the logged-in candidate, mapping keys in the saved_jobs table."),
        ("/candidate/dashboard", "GET", "Candidate", "Candidate Session", "Primary candidate command center. Fetches and displays applied job statuses, bookmarked listings, work experiences, academic education history, and active job alerts."),
        ("/candidate/profile/update", "POST", "Candidate", "Candidate Session", "Processes updates to the profile details (headline, summary, comma-separated skills list, LinkedIn, GitHub, portfolio)."),
        ("/candidate/experience/add", "POST", "Candidate", "Candidate Session", "Inserts a new employment history log, setting start/end dates and current employment flags."),
        ("/candidate/experience/delete/<int:exp_id>", "POST", "Candidate", "Candidate Session", "Deletes a specified work experience record, ensuring the logged-in user owns the record."),
        ("/candidate/education/add", "POST", "Candidate", "Candidate Session", "Inserts a new academic record mapping degree, school, major, and graduation year."),
        ("/candidate/education/delete/<int:edu_id>", "POST", "Candidate", "Candidate Session", "Deletes a specified education record, verifying user ownership."),
        ("/upload_resume", "POST", "Candidate", "Candidate Session", "Parses and validates uploaded files. Restricts files to PDF, DOC, and DOCX formats. Saves file using unique user-id signatures, updating `candidate_profiles`."),
        ("/candidate/alerts/add", "POST", "Candidate", "Candidate Session", "Creates a career alerting profile storing custom keywords, location, model, and check frequency."),
        ("/candidate/alerts/delete/<int:alert_id>", "POST", "Candidate", "Candidate Session", "Removes a specific job alert criteria mapping from the database."),
        
        # Recruiter
        ("/recruiter/dashboard", "GET", "Recruiter", "Recruiter Session", "Recruiter home base. Computes real-time statistics (total posted jobs, total candidate applications) and lists recruiter-posted jobs with applicant counts."),
        ("/recruiter/job/<int:job_id>/applicants", "GET", "Recruiter", "Recruiter Session", "Displays all candidates who applied to a specific job. Displays profiles, headlines, skills, social links, and resume downloads. Supports keyword filtering across applicant skills."),
        ("/recruiter/application/<int:application_id>/status", "POST", "Recruiter", "Recruiter Session", "Alters an applicant's evaluation state. Restricts input to valid statuses. Redirects to applicant dashboard."),
        ("/post_job", "POST", "Recruiter", "Recruiter Session", "Renders and processes job posting requests. Links listing with company ID. Sets salary ranges and skills tags, saving record to the jobs table."),
        ("/delete_job/<int:job_id>", "POST", "Recruiter", "Recruiter Session", "Removes job listing, cascading deletions to applications and bookmarks.")
    ]

    sec11_install = (
        "Follow these steps to set up and run the Job Portal Management System locally:\n\n"
        "1. Prerequisites:\n"
        "   - Ensure Python 3.8+ is installed on your computer.\n"
        "   - Ensure MySQL Server (e.g., MySQL Community Server or XAMPP) is installed and active on localhost.\n\n"
        "2. Step 1: Clone or Copy Project Files:\n"
        "   Extract the project files into a directory (e.g., `C:\\job-portal-management-system`).\n\n"
        "3. Step 2: Install Python Dependencies:\n"
        "   Open a terminal (command prompt or PowerShell) in the project directory and run:\n"
        "   ```bash\n"
        "   pip install -r requirements.txt\n"
        "   ```\n"
        "   Dependencies installed: Flask, PyMySQL, python-dotenv, and Werkzeug.\n\n"
        "4. Step 3: Configure Database Server:\n"
        "   - The default configuration connects to MySQL on `localhost` using user `root` and password `root`.\n"
        "   - If your MySQL server has a different root password, modify the credentials in `database.py` and `app.py` "
        "inside the database connection functions:\n"
        "     - `pymysql.connect(host='localhost', user='root', password='YOUR_PASSWORD')`\n\n"
        "5. Step 4: Initialize the Database Schema:\n"
        "   Run the database initialization script. This creates the database `jobportal` and all 9 tables:\n"
        "   ```bash\n"
        "   python database.py\n"
        "   ```\n"
        "   The terminal will print confirmation: 'Connected to database successfully. Creating tables...' followed by 'Database tables created/updated successfully!'.\n\n"
        "6. Step 5: Start the Web Server:\n"
        "   Start the Flask development server by running:\n"
        "   ```bash\n"
        "   python app.py\n"
        "   ```\n"
        "   The Flask app will start, showing output:\n"
        "   `* Running on http://127.0.0.1:5000` (Press CTRL+C to quit)\n\n"
        "7. Step 6: Access the Application:\n"
        "   Open a web browser and navigate to `http://127.0.0.1:5000` to access the Job Portal."
    )

    sec12_screenshots = [
        ("Homepage View", "Displays the hero landing banner, core search filters, and a list of 6 featured jobs recently posted by recruiters. Includes clean global navigation links for candidate/recruiter login."),
        ("User Login / Registration Interface", "Renders the authentication form with options to toggle between Candidate and Recruiter roles. Inputs are validated on submission."),
        ("Candidate Profile Portal & Dashboard", "Shows the logged-in candidate's dynamic interface, comprising sections for active applications (with tracking status), saved bookmarks, work experience history logs, and education log fields."),
        ("Job Details Page with dynamic Skill-Match Metric", "Displays the detailed requirements for a selected job posting, including job type, salary, location, and skills description. A dynamic scorecard displays the calculated skill match score (%), highlighting matching and missing skills."),
        ("Recruiter Management Hub", "Shows a list of jobs posted by the logged-in recruiter, showing key stats like applicant counts, and options to post or delete jobs."),
        ("Applicant Tracking Panel & Skills Filtering", "Displays the list of candidates who have applied for a selected job posting. Recruiters can download resumes, review social profiles, search candidate skills, and update applicant statuses ('Reviewed', 'Interviewing', 'Offered', 'Rejected').")
    ]

    sec13_challenges = (
        "During the design and implementation of the Job Portal Management System, several core challenges were encountered:\n\n"
        "1. Dynamic Real-time Skill Matching:\n"
        "   - Problem: Extracting and matching candidate skills with unstructured text in job requirements was difficult, as candidates write skills as lists (e.g., 'Python, Django') while jobs contain long narrative descriptions.\n"
        "   - Solution: Designed a skill-match parser that maps technical terms to normalized keys, scanning the job title and descriptions to identify intersections and calculate a percentage score.\n\n"
        "2. Database Bootstrap and Synchronization:\n"
        "   - Problem: In a modular environment, database schemas can become out-of-sync when new tables are added (like profiles, education, and alerts).\n"
        "   - Solution: Added robust schema migration checks within `database.py` and `app.py` startup routines to automatically create tables if they do not exist and insert missing fields to keep database schemas updated without data loss.\n\n"
        "3. Secure Multi-format File Uploading:\n"
        "   - Problem: Allowing public file uploads introduces security risks (like uploading scripts or overwriting files).\n"
        "   - Solution: Implemented extension validation (restricting uploads to .pdf, .doc, and .docx), sanitized file names with a unique user-ID prefix (`resume_user_X_filename`), and saved files securely outside the web-accessible templates directory."
    )

    sec14_future = (
        "The current system provides a solid foundation, and the following features are planned for future versions:\n\n"
        "1. AI-Powered Semantic Matcher: Integrate Natural Language Processing (NLP) model embeddings (like BERT) to match candidates based on contextual experience, rather than exact keyword intersections.\n"
        "2. Built-in SMTP Email Alerts: Integrate automated email dispatch routines (using Flask-Mail or SMTP libraries) to send matching job alerts directly to candidates' email addresses on a daily or weekly schedule.\n"
        "3. Secure Real-Time Chat System: Implement WebSockets (Flask-SocketIO) to enable direct messaging between recruiters and prospective candidates within the portal.\n"
        "4. In-App Assessment Engine: Allow recruiters to assign coding challenges or multiple-choice questions to applicants, tracking results on the recruiter's applicant evaluation screen."
    )

    sec15_conclusion = (
        "The Job Portal Management System successfully automates corporate recruitment and job application workflows. "
        "By utilizing a relational MySQL database and a Python-Flask backend, the system achieves a robust MVC architecture "
        "that separates candidate profile tracking, advanced job filtering, and recruiter applicant management.\n\n"
        "Key features like the Dynamic Skill Match Scorecard provide actionable feedback for job seekers, "
        "while recruiter dashboards allow employers to filter applications and manage the hiring pipeline. "
        "The project demonstrates how standard web engineering principles and clean relational database structures "
        "can build secure, scalable solutions that streamline hiring."
    )

    # ---------------------------------------------------------------------------
    # GENERATE MARKDOWN FILE (TECHNICAL_DOCUMENTATION.md)
    # ---------------------------------------------------------------------------
    print("Writing Markdown version: TECHNICAL_DOCUMENTATION.md...")
    md_content = []
    
    # Title Page
    md_content.append(f"# {title_page['title']}\n")
    md_content.append(f"### {title_page['subtitle']}\n")
    md_content.append(f"{title_page['submitted_by']}\n")
    md_content.append(f"{title_page['submitted_to']}\n")
    md_content.append(f"**Date:** {title_page['date']}\n")
    md_content.append("\n---\n\n")
    
    # 1. Project Overview
    md_content.append("## 1. Project Overview\n")
    md_content.append(sec1_overview + "\n\n")
    
    # 2. Problem Statement
    md_content.append("## 2. Problem Statement\n")
    md_content.append(sec2_problem + "\n\n")
    
    # 3. Objectives
    md_content.append("## 3. Objectives\n")
    md_content.append(sec3_objectives + "\n\n")
    
    # 4. Features
    md_content.append("## 4. Key Features\n")
    md_content.append("### Candidate Features\n")
    for feat in sec4_features["candidate"]:
        md_content.append(f"- {feat}\n")
    md_content.append("\n### Recruiter Features\n")
    for feat in sec4_features["recruiter"]:
        md_content.append(f"- {feat}\n")
    md_content.append("\n")
    
    # 5. Technologies Used
    md_content.append("## 5. Technologies Used\n")
    for tech, desc in sec5_tech:
        md_content.append(f"- **{tech}**: {desc}\n")
    md_content.append("\n")
    
    # 6. System Architecture
    md_content.append("## 6. System Architecture\n")
    md_content.append(sec6_arch + "\n\n")
    
    # 7. Module Explanation
    md_content.append("## 7. Module Explanation\n")
    for mod_name, mod_desc in sec7_modules:
        md_content.append(f"### {mod_name}\n")
        md_content.append(mod_desc + "\n\n")
        
    # 8. Database Schema Explanation
    md_content.append("## 8. Database Schema Explanation\n")
    for tbl in db_tables:
        md_content.append(f"### Table: `{tbl['name']}`\n")
        md_content.append(f"*{tbl['desc']}*\n\n")
        md_content.append("| Column Name | Data Type | Constraints | Description |\n")
        md_content.append("|---|---|---|---|\n")
        for col in tbl["cols"]:
            md_content.append(f"| `{col[0]}` | {col[1]} | {col[2]} | {col[3]} |\n")
        md_content.append("\n")
        
    # 9. Workflow
    md_content.append("## 9. Workflow Diagram & Details\n")
    md_content.append("```text\n" + sec9_workflows + "\n```\n\n")
    
    # 10. API Route Details
    md_content.append("## 10. API Route & Endpoint Details\n")
    md_content.append("| Route URL | HTTP Method | Access Level | Session Required | Description |\n")
    md_content.append("|---|---|---|---|---|\n")
    for route in api_routes:
        md_content.append(f"| `{route[0]}` | {route[1]} | {route[2]} | {route[3]} | {route[4]} |\n")
    md_content.append("\n")
    
    # 11. Installation Steps
    md_content.append("## 11. Installation Steps\n")
    md_content.append(sec11_install + "\n\n")
    
    # 12. Screenshots Placeholders
    md_content.append("## 12. Screenshots & User Interface Layouts\n")
    for title, desc in sec12_screenshots:
        md_content.append(f"### [Screenshot] {title}\n")
        md_content.append(f"*{desc}*\n")
        md_content.append(f"> **Placeholder Note:** Add screenshot of '{title}' here (dimensions: 16:9 ratio, centered).\n\n")
        
    # 13. Challenges Faced
    md_content.append("## 13. Technical Challenges Faced\n")
    md_content.append(sec13_challenges + "\n\n")
    
    # 14. Future Scope
    md_content.append("## 14. Future Scope\n")
    md_content.append(sec14_future + "\n\n")
    
    # 15. Conclusion
    md_content.append("## 15. Conclusion\n")
    md_content.append(sec15_conclusion + "\n")
    
    # Write MD file
    with open("TECHNICAL_DOCUMENTATION.md", "w", encoding="utf-8") as f:
        f.writelines(md_content)
    print("Markdown file generated successfully!")

    # ---------------------------------------------------------------------------
    # GENERATE MS WORD FILE (TECHNICAL_DOCUMENTATION.docx)
    # ---------------------------------------------------------------------------
    try:
        import docx
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
        from docx.oxml import OxmlElement, parse_xml
        from docx.oxml.ns import nsdecls, qn
        
        print("Writing MS Word version: TECHNICAL_DOCUMENTATION.docx...")
        doc = Document()
        
        # Configure standard page margins (1 inch = 72 pt)
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
            section.left_margin = Inches(1)
            section.right_margin = Inches(1)
            
            # Setup Page Headers/Footers
            section.different_first_page_header_footer = True
            header = section.header
            header_p = header.paragraphs[0]
            header_p.text = "Job Portal Management System — Technical Documentation"
            header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            
            footer = section.footer
            footer_p = footer.paragraphs[0]
            footer_p.text = "Job Portal Management System | Page "
            footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
        # Helper to apply standard styles to run
        def set_font(run, name="Arial", size=11, bold=False, italic=False, color=None):
            run.font.name = name
            run.font.size = Pt(size)
            run.bold = bold
            run.italic = italic
            if color:
                run.font.color.rgb = color
                
        # Helper to style paragraph
        def style_paragraph(p, space_before=0, space_after=6, line_spacing=1.15):
            p.paragraph_format.space_before = Pt(space_before)
            p.paragraph_format.space_after = Pt(space_after)
            p.paragraph_format.line_spacing = line_spacing

        # Color definitions
        PRIMARY_COLOR = RGBColor(16, 44, 87)    # Deep Navy
        SECONDARY_COLOR = RGBColor(53, 162, 235) # Light Blue
        TEXT_COLOR = RGBColor(40, 40, 40)        # Dark grey
        
        # Helper for adding formatted headings
        def add_heading_1(text):
            p = doc.add_paragraph()
            style_paragraph(p, space_before=18, space_after=8)
            run = p.add_run(text)
            set_font(run, size=16, bold=True, color=PRIMARY_COLOR)
            p.paragraph_format.keep_with_next = True
            return p
            
        def add_heading_2(text):
            p = doc.add_paragraph()
            style_paragraph(p, space_before=14, space_after=6)
            run = p.add_run(text)
            set_font(run, size=13, bold=True, color=PRIMARY_COLOR)
            p.paragraph_format.keep_with_next = True
            return p
            
        def add_heading_3(text):
            p = doc.add_paragraph()
            style_paragraph(p, space_before=10, space_after=4)
            run = p.add_run(text)
            set_font(run, size=11, bold=True, color=PRIMARY_COLOR)
            p.paragraph_format.keep_with_next = True
            return p
            
        def add_body_p(text, bold_prefix=None):
            p = doc.add_paragraph()
            style_paragraph(p, space_before=0, space_after=6, line_spacing=1.15)
            if bold_prefix:
                run_p = p.add_run(bold_prefix)
                set_font(run_p, size=11, bold=True, color=TEXT_COLOR)
            run = p.add_run(text)
            set_font(run, size=11, color=TEXT_COLOR)
            return p
            
        def add_bullet_p(text, bold_prefix=None):
            p = doc.add_paragraph(style='List Bullet')
            style_paragraph(p, space_before=0, space_after=4, line_spacing=1.15)
            if bold_prefix:
                run_p = p.add_run(bold_prefix)
                set_font(run_p, size=11, bold=True, color=TEXT_COLOR)
            run = p.add_run(text)
            set_font(run, size=11, color=TEXT_COLOR)
            return p
            
        def style_table_cell(cell, bg_color=None, text_color=None, text_size=10, bold=False, text_align=WD_ALIGN_PARAGRAPH.LEFT):
            # Alignment and padding
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.alignment = text_align
            style_paragraph(p, space_before=2, space_after=2, line_spacing=1.0)
            
            # Apply background color
            if bg_color:
                shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>')
                cell._tc.get_or_add_tcPr().append(shading_elm)
                
            for run in p.runs:
                set_font(run, size=text_size, bold=bold, color=text_color)
                
        # -------------------------------------------------------------
        # 1. TITLE PAGE
        # -------------------------------------------------------------
        # Padding before title
        for _ in range(3):
            doc.add_paragraph()
            
        p_title = doc.add_paragraph()
        p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_paragraph(p_title, space_before=0, space_after=12)
        run_title = p_title.add_run(title_page["title"])
        set_font(run_title, size=24, bold=True, color=PRIMARY_COLOR)
        
        p_sub = doc.add_paragraph()
        p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_paragraph(p_sub, space_before=0, space_after=24)
        run_sub = p_sub.add_run(title_page["subtitle"])
        set_font(run_sub, size=14, bold=False, color=SECONDARY_COLOR)
        
        for _ in range(6):
            doc.add_paragraph()
            
        p_by = doc.add_paragraph()
        p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_paragraph(p_by, space_before=0, space_after=18)
        run_by = p_by.add_run(title_page["submitted_by"])
        set_font(run_by, size=11, bold=False, color=TEXT_COLOR)
        
        p_to = doc.add_paragraph()
        p_to.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_paragraph(p_to, space_before=0, space_after=18)
        run_to = p_to.add_run(title_page["submitted_to"])
        set_font(run_to, size=11, bold=False, color=TEXT_COLOR)
        
        p_date = doc.add_paragraph()
        p_date.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style_paragraph(p_date, space_before=0, space_after=12)
        run_date = p_date.add_run(f"Date: {title_page['date']}")
        set_font(run_date, size=11, bold=True, color=TEXT_COLOR)
        
        doc.add_page_break()
        
        # -------------------------------------------------------------
        # 2. SECTIONS CONTENT
        # -------------------------------------------------------------
        
        # 1. Project Overview
        add_heading_1("1. Project Overview")
        add_body_p(sec1_overview)
        
        # 2. Problem Statement
        add_heading_1("2. Problem Statement")
        paragraphs = sec2_problem.split("\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3.") or para.startswith("4.") or para.startswith("5."):
                    parts = para.split(":", 1)
                    if len(parts) == 2:
                        add_bullet_p(parts[1], bold_prefix=parts[0] + ":")
                    else:
                        add_bullet_p(para)
                else:
                    add_body_p(para)
                    
        # 3. Objectives
        add_heading_1("3. Objectives")
        paragraphs = sec3_objectives.split("\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3.") or para.startswith("4.") or para.startswith("5."):
                    add_bullet_p(para[2:].strip())
                else:
                    add_body_p(para)
                    
        # 4. Features
        add_heading_1("4. Key Features")
        add_heading_2("Candidate Management Portal")
        for feat in sec4_features["candidate"]:
            parts = feat.split(":", 1)
            add_bullet_p(parts[1], bold_prefix=parts[0] + ":")
            
        add_heading_2("Recruiter Management Portal")
        for feat in sec4_features["recruiter"]:
            parts = feat.split(":", 1)
            add_bullet_p(parts[1], bold_prefix=parts[0] + ":")
            
        # 5. Technologies Used
        add_heading_1("5. Technologies Used")
        for tech, desc in sec5_tech:
            add_bullet_p(" " + desc, bold_prefix=tech + ":")
            
        # 6. System Architecture
        add_heading_1("6. System Architecture")
        paragraphs = sec6_arch.split("\n\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3."):
                    parts = para.split(":", 1)
                    add_bullet_p(parts[1], bold_prefix=parts[0] + ":")
                else:
                    add_body_p(para)
                    
        # 7. Module Explanation
        add_heading_1("7. Module Explanation")
        for mod_name, mod_desc in sec7_modules:
            add_heading_2(mod_name)
            add_body_p(mod_desc)
            
        # 8. Database Schema Explanation
        add_heading_1("8. Database Schema Explanation")
        add_body_p(
            "The backend relational database is built on MySQL, consisting of 9 interconnected tables designed "
            "with strict referential integrity rules (Cascading deletes) to prevent orphaned data records. "
            "Below is the comprehensive details of all tables:"
        )
        
        for tbl in db_tables:
            add_heading_2(f"Table Name: {tbl['name']}")
            add_body_p(tbl['desc'], bold_prefix="Description: ")
            
            # Create a Word Table
            # 4 Columns: Column Name, Data Type, Constraints, Description
            table = doc.add_table(rows=1, cols=4)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.style = 'Table Grid'
            
            # Header Row
            hdr_cells = table.rows[0].cells
            hdr_titles = ["Column Name", "Data Type", "Constraints", "Description"]
            for i, title in enumerate(hdr_titles):
                hdr_cells[i].text = title
                style_table_cell(hdr_cells[i], bg_color="102C57", text_color=RGBColor(255, 255, 255), bold=True, text_size=10)
                
            # Data Rows
            for col in tbl["cols"]:
                row_cells = table.add_row().cells
                row_cells[0].text = col[0]
                row_cells[1].text = col[1]
                row_cells[2].text = col[2]
                row_cells[3].text = col[3]
                
                # Style data row cells
                for i in range(4):
                    # Style PK column
                    is_pk = "PRIMARY KEY" in col[2]
                    style_table_cell(row_cells[i], bg_color="F5F7F8" if is_pk else None, bold=is_pk, text_size=9)
            
            # Spacing after table
            doc.add_paragraph()
            
        # 9. Workflow
        add_heading_1("9. System Workflow")
        add_body_p(
            "The interactions between the candidate role and recruiter role are diagrammed below, "
            "showing the primary path from register account to application status monitoring:"
        )
        
        # Represent workflow as formatted blocks
        add_heading_2("Candidate Activity Diagram Sequence")
        add_bullet_p("Account Registration: Access registration panel and select candidate role.")
        add_bullet_p("Profile Setup: Establish headline, biography summary, and a list of key technical skills.")
        add_bullet_p("Curriculum Vitae logs: Append work history entries and graduation records.")
        add_bullet_p("Resume Uploading: Upload PDF or MS Word file (securely stored in root).")
        add_bullet_p("Search Job Postings: Perform search based on skills, locations, models, and types.")
        add_bullet_p("Review Fit Metric: Inspect dynamically generated Match Score on selected listings.")
        add_bullet_p("Job Actions: Bookmark the listing in Saved Locker or click Apply to submit application.")
        
        add_heading_2("Recruiter Activity Diagram Sequence")
        add_bullet_p("Employer Onboarding: Complete recruiter registration details.")
        add_bullet_p("Vacancy Creation: Post employment vacancies detailing salary, criteria, and filters.")
        add_bullet_p("Management Dashboard: View statistics on jobs posted and active candidate counts.")
        add_bullet_p("Review Board: Click applicants log to display individual profiles and matching statuses.")
        add_bullet_p("Applicant Filtering: Apply queries to instantly search candidates matching specific skill keywords.")
        add_bullet_p("Evaluate Resume: Download the original candidate resume and review career details.")
        add_bullet_p("Status Transitioning: Change pipeline status dropdown, which immediately propagates back to candidate.")
        
        # 10. API Route Details
        add_heading_1("10. API Route & Endpoint Details")
        add_body_p(
            "The Flask application acts as a routing engine. Below is the full directory list of all "
            "routes, HTTP methods, access tiers, and descriptive functions:"
        )
        
        table = doc.add_table(rows=1, cols=5)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.style = 'Table Grid'
        
        # Header Row
        hdr_cells = table.rows[0].cells
        hdr_titles = ["Route URL", "Method", "Role Access", "Session Tier", "Description"]
        for i, title in enumerate(hdr_titles):
            hdr_cells[i].text = title
            style_table_cell(hdr_cells[i], bg_color="102C57", text_color=RGBColor(255, 255, 255), bold=True, text_size=10)
            
        for route in api_routes:
            row_cells = table.add_row().cells
            row_cells[0].text = route[0]
            row_cells[1].text = route[1]
            row_cells[2].text = route[2]
            row_cells[3].text = route[3]
            row_cells[4].text = route[4]
            
            # Light grey color for private paths
            bg = "F9F9F9" if route[2] != "Public" else None
            for i in range(5):
                style_table_cell(row_cells[i], bg_color=bg, text_size=8)
                
        doc.add_paragraph()
        
        # 11. Installation Steps
        add_heading_1("11. Deployment and Installation Guide")
        paragraphs = sec11_install.split("\n\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3.") or para.startswith("4.") or para.startswith("5.") or para.startswith("6.") or para.startswith("7."):
                    add_body_p(para[3:].strip(), bold_prefix=para[:3] + " ")
                else:
                    add_body_p(para)
                    
        # 12. Screenshots Placeholders
        add_heading_1("12. User Interface Screen Layouts")
        add_body_p(
            "Below is the structured layout blueprint representing all core interfaces in the system. "
            "Each placeholder indicates where screenshots should be inserted for college project logs:"
        )
        for title, desc in sec12_screenshots:
            add_heading_2(title)
            add_body_p(desc)
            
            # Screenshot border box representation
            p_box = doc.add_paragraph()
            p_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
            style_paragraph(p_box, space_before=6, space_after=12)
            run_box = p_box.add_run(
                f"\n+-------------------------------------------------------------+\n"
                f"|                                                             |\n"
                f"|                 SCREENSHOT PLACEHOLDER:                     |\n"
                f"|                 {title.upper()}                     |\n"
                f"|                                                             |\n"
                f"+-------------------------------------------------------------+\n"
            )
            set_font(run_box, size=10, bold=True, color=SECONDARY_COLOR, name="Courier New")
            
        # 13. Challenges Faced
        add_heading_1("13. Technical Challenges & Solutions")
        paragraphs = sec13_challenges.split("\n\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3."):
                    add_body_p(para[3:].strip(), bold_prefix=para[:3] + " ")
                else:
                    add_body_p(para)
                    
        # 14. Future Scope
        add_heading_1("14. Future Expansion Capabilities")
        paragraphs = sec14_future.split("\n\n")
        for para in paragraphs:
            if para.strip():
                if para.startswith("1.") or para.startswith("2.") or para.startswith("3.") or para.startswith("4."):
                    add_body_p(para[3:].strip(), bold_prefix=para[:3] + " ")
                else:
                    add_body_p(para)
                    
        # 15. Conclusion
        add_heading_1("15. Conclusion")
        add_body_p(sec15_conclusion)
        
        # Save Docx file
        doc.save("TECHNICAL_DOCUMENTATION.docx")
        print("Microsoft Word document generated successfully!")
        
    except ImportError:
        print("Warning: python-docx not found. Skipping word document generation.")
        print("Please run `pip install python-docx` and retry.")

if __name__ == "__main__":
    create_markdown_and_docx()
