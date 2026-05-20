# JOB PORTAL MANAGEMENT SYSTEM
### A Comprehensive Technical Documentation and Project Report
Submitted by:
[Your Name]
Roll No: [Your Roll Number]
Degree: Bachelor of Technology / Computer Application
Submitted to:
Department of Computer Science & Engineering
[University/College Name]
**Date:** May 2026

---

## 1. Project Overview
In the modern digital era, the landscape of recruitment and job seeking has shifted dramatically from traditional print classifieds to dynamic, web-based systems. The Job Portal Management System is a state-of-the-art web application designed to bridge the gap between prospective job seekers (candidates) and employers (recruiters). Built using the robust Python-Flask web framework and a MySQL relational database backend, this platform provides an interactive ecosystem where recruiters can post employment opportunities and manage applicants, while candidates can construct comprehensive professional profiles, search for jobs using granular criteria, upload digital resumes, track their applications, and calculate their qualification match scores in real time.

The system enforces strict role segregation. Candidates are provided with an intuitive portal centered around self-promotion, career tracking, and personalized notifications. Recruiter accounts are centered on administrative dashboards, applicant tracking pipelines, and job lifecycle management. By automating these processes, the Job Portal Management System eliminates clerical overhead, reduces time-to-hire, and improves the efficiency of talent acquisition.

## 2. Problem Statement
Traditional recruitment processes suffer from significant inefficiencies, fragmented workflows, and high administrative costs. The primary challenges in the current domain include:

1. Manual Screening Fatigue: Recruiters are forced to manually sift through hundreds of unstructured resumes submitted via email, leading to errors, cognitive fatigue, and extended hiring timelines.
2. Absence of Direct Skill-Matching: Job seekers frequently apply for roles without understanding how well their skills align with the requirements. Similarly, recruiters lack a visual, instant mechanism to filter candidates based on exact skill sets.
3. Profile Fragmentation: Candidates are forced to store work experience, education history, and actual resumes in disjointed environments, preventing a consolidated view of their profile.
4. Inflexible Filtering: Existing search mechanisms on basic platforms lack multi-faceted search criteria (e.g., matching job types, experience levels, and work models simultaneously).
5. Poor Status Tracking: Applicants are often left in the dark regarding their application progress, leading to a poor candidate experience.

## 3. Objectives
The primary objectives of the Job Portal Management System are:

1. To develop a centralized, secure web-based platform with distinct portals for job seekers and recruiters.
2. To automate candidate profile building by providing structured data logs for work experience, education history, and direct resume document uploads.
3. To implement a dynamic, keyword-based Skill Match Score algorithm that compares a candidate's listed skills with job requirements in real-time when viewing job details.
4. To offer advanced search and multi-tiered filtering capabilities (location, job type, work model, experience level) to refine search results accurately.
5. To streamline the applicant review pipeline for recruiters by providing built-in status updates (e.g., 'New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected') and interactive applicant skill-filtering.

## 4. Key Features
### Candidate Features
- User Authentication: Secure registration and login with role identification.
- Dynamic Profile Builder: Add professional headlines, summaries, and comma-separated technical skills.
- Work Experience Tracker: Track previous employers, job titles, start/end dates, current employment status, and descriptions.
- Education Log: Record academic degrees, institutions, fields of study, and graduation years.
- Resume Upload Portal: Upload resumes in PDF, DOC, or DOCX formats with secure storage on the server.
- Multi-faceted Job Search: Search by keywords/skills, location, job types (Full-time, Part-time, Contract, Internship), experience levels (Entry, Mid, Senior), and work models (On-site, Remote, Hybrid).
- Skill-Match Scorecard: A dynamic widget in the job details page displaying matching skills, missing skills, and a percentage-based match score.
- Saved Jobs Locker: Save specific job postings for future review and application.
- Job Alerts Subscriptions: Setup custom alerts with filters (keywords, location, frequency) to subscribe to matching opportunities.

### Recruiter Features
- Company Directory Assignment: Automated registration within the employer's organization database.
- Job Lifecycle Management: Post, edit, and delete job listings, specifying job type, experience level, work model, and salary ranges.
- Comprehensive Applicant Tracker: View a complete list of job seekers who applied to a specific job posting.
- Applicant Skill Filtering: Sift through applicant lists using specialized keyword queries matching candidate profile skills.
- Interactive Resume Review: Instantly download candidate resumes directly from the recruiter dashboard.
- Pipeline Status Updates: Advance or reject applicants through structured dropdown actions (New -> Reviewed -> Interviewing -> Offered/Rejected).

## 5. Technologies Used
- **Python 3.x**: The core programming language chosen for its readability, clean syntax, and rich ecosystem of web frameworks and database connectors.
- **Flask (>=3.0.0)**: A lightweight Web Server Gateway Interface (WSGI) microframework in Python. Chosen for its simplicity, extensibility, and ease of routing/session management without unnecessary boilerplate.
- **Jinja2 Templates**: The default templating engine for Flask. It dynamically compiles backend Python variables and control structures directly into modern HTML files on the server side.
- **MySQL Server**: A robust, scalable Relational Database Management System (RDBMS) utilized to persist tabular data across 9 interconnected relational tables.
- **PyMySQL Connector**: A pure-Python MySQL client library that allows the Flask application to execute SQL queries, execute transactions, and fetch dictionary-mapped database records.
- **Werkzeug**: A comprehensive WSGI web application library. The system uses it for secure session key cryptographic signing and secure file upload handling.
- **Bootstrap 5 & CSS3**: Modern user interface styling framework combined with custom Vanilla CSS for visual appeal, glassmorphic dashboards, and responsive layouts.
- **python-dotenv**: Enables the secure reading of application configurations and environment variables from a localized environment file.

## 6. System Architecture
The Job Portal Management System is engineered using the Model-View-Controller (MVC) architectural pattern, providing a clean separation of concerns:

1. Model: Implemented through SQL schemas defined in `database.py`. The database represents the system's data models and constraints. PyMySQL acts as the abstraction layer to query and manipulate this state.
2. View: Comprises interactive Jinja2 HTML templates styled with CSS3/Bootstrap 5. Views receive context from the controller and render data dynamically for the client's browser.
3. Controller: Structured within `app.py`. Flask routes handle incoming HTTP requests (GET/POST), parse session details, execute business logic (such as checking skill matches and saving uploads), invoke database queries, and return appropriate views or redirection links.

The operational lifecycle of the system operates as a classic Client-Server Request-Response architecture:
  - The user triggers an action (e.g., clicking 'Apply') which sends an HTTP POST request to the server.
  - The Flask controller intercepts the request, verifies authentication in the active cookie-based session, and runs the database transactions.
  - MySQL executes the changes under relational integrity and returns the query result.
  - The controller flashes a feedback message and renders the updated template back to the client web browser.

## 7. Module Explanation
### Authentication & Session Module
Handles secure user registration, password processing, and login. Users select a role ('candidate' or 'recruiter') which is written to the database. Upon login, Flask uses encrypted Werkzeug cookies to save `user_id`, `role`, and `name` in the active browser session. Role-based middleware logic blocks recruiters from opening candidate dashboards, and vice-versa, redirecting unauthorized requests.

### Job Posting & Discovery Module
Manages the lifecycle of employment listings. Recruiters can post jobs by defining fields (title, type, salary range, description, experience level, and work model). The search engine uses SQL queries parameterized with wildcard operators (`LIKE %search%`) and logical filters (`IN (...)`) to search through posted listings dynamically, preventing SQL injection.

### Candidate Profile & Resume Locker Module
Allows candidates to create professional profiles. The system features separate relational tables for Work Experience and Education history, enabling candidates to add or delete multiple entries. The resume uploader secures filenames using cryptographic user-id tags, stores documents in a dedicated `uploads/` directory, and serves files securely using Flask's `send_from_directory` to prevent directory traversal attacks.

### Application Pipeline Module
Facilitates the job application process. When a candidate clicks 'Apply', a record is added to the `applications` table with a default status of 'New'. Recruiters view these applications, filter them by skill keywords, download resumes, and update statuses ('Reviewed', 'Interviewing', 'Offered', 'Rejected'). status changes are immediately updated on the candidate's dashboard.

### Dynamic Skill-Match Engine Module
When a candidate views a job's details, the controller fetches the candidate's profile skills and searches the job's title and description for matching keywords using a compiled dictionary of technical terms. The match score is dynamically calculated as: (Number of Matches / Total Required Skills) * 100. It separates matching and missing skills, helping candidates understand their suitability.

### Job Alerts Subscriptions Module
Enables candidates to save career search parameters as active alerts. Candidates define keywords, locations, job types, and preferred check frequencies. These alert configurations are stored in the database, allowing automated background tasks to identify new matching jobs based on subscriber preferences.

## 8. Database Schema Explanation
### Table: `users`
*Stores account credentials, profile roles, and registration timestamps.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `user_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each user account. |
| `fullname` | VARCHAR(100) | NOT NULL | The legal name of the user. |
| `email` | VARCHAR(100) | UNIQUE, NOT NULL | Email address used as username credentials. |
| `password` | VARCHAR(255) | NOT NULL | Hashed password for login security. |
| `role` | ENUM('candidate', 'recruiter') | NOT NULL | Role defining system access permissions. |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp of account registration. |

### Table: `companies`
*Stores detailed organization profiles for job postings.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `company_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each company entry. |
| `company_name` | VARCHAR(200) | NOT NULL | Official name of the employing company. |
| `location` | VARCHAR(100) | NULL | Headquarters or primary office location. |
| `description` | TEXT | NULL | Detailed narrative of company business and values. |

### Table: `jobs`
*Contains detailed employment listings published by recruiters.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `job_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the job listing. |
| `recruiter_id` | INT | FOREIGN KEY -> users(user_id) | Link to the recruiter who posted the job. |
| `company_id` | INT | FOREIGN KEY -> companies(company_id) | Link to the employing organization. |
| `title` | VARCHAR(200) | NOT NULL | Official title of the position (e.g. Software Engineer). |
| `job_type` | VARCHAR(50) | NOT NULL | Employment contract type (e.g. Full-time, Part-time). |
| `location` | VARCHAR(100) | NOT NULL | City, State or Country of employment. |
| `salary` | VARCHAR(100) | NULL | Textual salary range descriptor (e.g. $80k - $100k). |
| `skills_required` | TEXT | NULL | Detailed text of skills, responsibilities, and criteria. |
| `experience_level` | ENUM('Entry', 'Mid', 'Senior') | DEFAULT 'Mid' | Target career level. |
| `work_model` | ENUM('On-site', 'Remote', 'Hybrid') | DEFAULT 'On-site' | Workplace model configuration. |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp of job publication. |

### Table: `applications`
*Tracks job applications submitted by candidates and recruiter evaluations.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `application_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for each application transaction. |
| `job_id` | INT | FOREIGN KEY -> jobs(job_id) | Link to the applied position. |
| `user_id` | INT | FOREIGN KEY -> users(user_id) | Link to the candidate applicant. |
| `status` | ENUM('New', 'Reviewed', 'Interviewing', 'Offered', 'Rejected') | DEFAULT 'New' | Current state of evaluation in hiring pipeline. |
| `applied_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp when candidate clicked apply. |

### Table: `saved_jobs`
*Bookmarks specific listings saved by candidates for later review.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `saved_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the bookmark record. |
| `job_id` | INT | FOREIGN KEY -> jobs(job_id) | Link to the bookmarked job. |
| `user_id` | INT | FOREIGN KEY -> users(user_id) | Link to the candidate user. |

### Table: `candidate_profiles`
*Stores structured candidate profile overviews and online links.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `profile_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique profile identifier. |
| `user_id` | INT | UNIQUE, FOREIGN KEY -> users(user_id) | Link to the owner candidate account. |
| `headline` | VARCHAR(200) | NULL | Professional tagline (e.g. Frontend Specialist). |
| `summary` | TEXT | NULL | Personal professional summary statement. |
| `skills` | TEXT | NULL | Comma-separated text of professional keywords/skills. |
| `linkedin_url` | VARCHAR(300) | NULL | Web link to LinkedIn professional profile. |
| `github_url` | VARCHAR(300) | NULL | Web link to GitHub software repository. |
| `portfolio_url` | VARCHAR(300) | NULL | Web link to personal portfolio website. |
| `resume_filename` | VARCHAR(300) | NULL | Stored filename of uploaded resume document. |
| `updated_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp of last modification. |

### Table: `work_experience`
*Stores historical employment positions held by candidates.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `exp_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the work entry. |
| `user_id` | INT | FOREIGN KEY -> users(user_id) | Link to the candidate account. |
| `job_title` | VARCHAR(200) | NOT NULL | Title held (e.g. Systems Analyst). |
| `company` | VARCHAR(200) | NOT NULL | Employing firm name. |
| `start_date` | VARCHAR(20) | NULL | Starting date (e.g. Oct 2023). |
| `end_date` | VARCHAR(20) | NULL | Ending date or NULL if current job. |
| `is_current` | TINYINT(1) | DEFAULT 0 | Boolean flag representing if this is active job (1 = Yes, 0 = No). |
| `description` | TEXT | NULL | Detailed narrative of achievements and duties. |

### Table: `education`
*Stores candidate academic history records.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `edu_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for education entry. |
| `user_id` | INT | FOREIGN KEY -> users(user_id) | Link to the candidate account. |
| `degree` | VARCHAR(200) | NOT NULL | Degree earned (e.g. M.Tech, B.Sc). |
| `institution` | VARCHAR(200) | NOT NULL | Name of university, institute, or school. |
| `graduation_year` | VARCHAR(10) | NULL | Graduation year. |
| `field_of_study` | VARCHAR(200) | NULL | Domain specialty (e.g. Computer Science). |

### Table: `job_alerts`
*Stores configured criteria for automatic email subscription matching.*

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| `alert_id` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the subscription alert. |
| `user_id` | INT | FOREIGN KEY -> users(user_id) | Link to the candidate user. |
| `keywords` | VARCHAR(200) | NULL | Keywords representing target positions. |
| `location` | VARCHAR(100) | NULL | Target location to match. |
| `job_type` | VARCHAR(50) | NULL | Preferred job types. |
| `experience_level` | VARCHAR(50) | NULL | Preferred experience level filter. |
| `work_model` | VARCHAR(50) | NULL | Preferred work model. |
| `frequency` | ENUM('Daily', 'Weekly') | DEFAULT 'Weekly' | Delivery frequency. |
| `is_active` | TINYINT(1) | DEFAULT 1 | Flag representing if active (1 = Yes, 0 = No). |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Timestamp of subscription creation. |

## 9. Workflow Diagram & Details
```text
Candidate Lifecycle Workflow:
--------------------------------------------------------------------------------
[Register Account] -> [Auto-Create Empty Profile] -> [Add Education & Experience]
                                                              |
                                                              v
[Upload Resume (PDF/DOC)] <-------------------- [Build Core Skills List]
         | 
         v
[Search Jobs with Advanced Filters] -> [View Job Details & Dynamic Match Score]
                                                              |
                     +----------------------------------------+--------------------+
                     |                                                             |
                     v                                                             v
             [Bookmark / Save Job]                                         [Apply for Position]
                                                                                   |
                                                                                   v
                                                                       [Track Pipeline Status]


Recruiter Lifecycle Workflow:
--------------------------------------------------------------------------------
[Register Account] -> [Establish Corporate Profile] -> [Post Job Openings]
                                                                |
                                                                v
[Review Job Dashboard] <------------------------------- [Job Appears Publicly]
         | 
         v
[Click 'View Applicants'] -> [Apply Keyword-Based Skill Filtering]
                                        |
                                        v
[Download Resume Document] -> [Change Status (e.g., Interviewing -> Offered / Rejected)]
```

## 10. API Route & Endpoint Details
| Route URL | HTTP Method | Access Level | Session Required | Description |
|---|---|---|---|---|
| `/` | GET | Public | None | Home page displaying a dynamic hero banner, core search bar, and 6 recently posted featured jobs. |
| `/login` | GET, POST | Public | None | Handles credential validation. GET renders login page. POST queries database and establishes session variables ('user_id', 'role', 'name'). Redirects based on role. |
| `/register` | GET, POST | Public | None | Processes new user registrations. Prevents duplicate emails. POST auto-creates an empty entry in candidate_profiles for candidate roles. Logs user in and redirects. |
| `/logout` | GET | Public | Active Session | Clears all cookie session dictionary variables and redirects to public home page with a flashed sign-out message. |
| `/jobs` | GET | Public | None | Primary search and filtering hub. Accepts URL arguments (`search`, `location`, multi-select `job_type`, `experience_level`, `work_model`). Executes dynamic SQL parameterized querying. |
| `/job/<int:job_id>` | GET | Public | Optional Session | Detailed description of a specific listing. Shows 3 similar listings. For logged-in candidates, dynamically calculates skill-matching matrix and flags if already applied. |
| `/uploads/<filename>` | GET | Authenticated | Active Session | Serves resume documents from secure server storage. Used by recruiters to download candidate resume attachments. |
| `/apply/<int:job_id>` | POST | Candidate | Candidate Session | Saves a new job application record in the database with status 'New', checking for existing applications first. |
| `/save_job/<int:job_id>` | POST | Candidate | Candidate Session | Bookmarks a job posting for the logged-in candidate, mapping keys in the saved_jobs table. |
| `/candidate/dashboard` | GET | Candidate | Candidate Session | Primary candidate command center. Fetches and displays applied job statuses, bookmarked listings, work experiences, academic education history, and active job alerts. |
| `/candidate/profile/update` | POST | Candidate | Candidate Session | Processes updates to the profile details (headline, summary, comma-separated skills list, LinkedIn, GitHub, portfolio). |
| `/candidate/experience/add` | POST | Candidate | Candidate Session | Inserts a new employment history log, setting start/end dates and current employment flags. |
| `/candidate/experience/delete/<int:exp_id>` | POST | Candidate | Candidate Session | Deletes a specified work experience record, ensuring the logged-in user owns the record. |
| `/candidate/education/add` | POST | Candidate | Candidate Session | Inserts a new academic record mapping degree, school, major, and graduation year. |
| `/candidate/education/delete/<int:edu_id>` | POST | Candidate | Candidate Session | Deletes a specified education record, verifying user ownership. |
| `/upload_resume` | POST | Candidate | Candidate Session | Parses and validates uploaded files. Restricts files to PDF, DOC, and DOCX formats. Saves file using unique user-id signatures, updating `candidate_profiles`. |
| `/candidate/alerts/add` | POST | Candidate | Candidate Session | Creates a career alerting profile storing custom keywords, location, model, and check frequency. |
| `/candidate/alerts/delete/<int:alert_id>` | POST | Candidate | Candidate Session | Removes a specific job alert criteria mapping from the database. |
| `/recruiter/dashboard` | GET | Recruiter | Recruiter Session | Recruiter home base. Computes real-time statistics (total posted jobs, total candidate applications) and lists recruiter-posted jobs with applicant counts. |
| `/recruiter/job/<int:job_id>/applicants` | GET | Recruiter | Recruiter Session | Displays all candidates who applied to a specific job. Displays profiles, headlines, skills, social links, and resume downloads. Supports keyword filtering across applicant skills. |
| `/recruiter/application/<int:application_id>/status` | POST | Recruiter | Recruiter Session | Alters an applicant's evaluation state. Restricts input to valid statuses. Redirects to applicant dashboard. |
| `/post_job` | POST | Recruiter | Recruiter Session | Renders and processes job posting requests. Links listing with company ID. Sets salary ranges and skills tags, saving record to the jobs table. |
| `/delete_job/<int:job_id>` | POST | Recruiter | Recruiter Session | Removes job listing, cascading deletions to applications and bookmarks. |

## 11. Installation Steps
Follow these steps to set up and run the Job Portal Management System locally:

1. Prerequisites:
   - Ensure Python 3.8+ is installed on your computer.
   - Ensure MySQL Server (e.g., MySQL Community Server or XAMPP) is installed and active on localhost.

2. Step 1: Clone or Copy Project Files:
   Extract the project files into a directory (e.g., `C:\job-portal-management-system`).

3. Step 2: Install Python Dependencies:
   Open a terminal (command prompt or PowerShell) in the project directory and run:
   ```bash
   pip install -r requirements.txt
   ```
   Dependencies installed: Flask, PyMySQL, python-dotenv, and Werkzeug.

4. Step 3: Configure Database Server:
   - The default configuration connects to MySQL on `localhost` using user `root` and password `root`.
   - If your MySQL server has a different root password, modify the credentials in `database.py` and `app.py` inside the database connection functions:
     - `pymysql.connect(host='localhost', user='root', password='YOUR_PASSWORD')`

5. Step 4: Initialize the Database Schema:
   Run the database initialization script. This creates the database `jobportal` and all 9 tables:
   ```bash
   python database.py
   ```
   The terminal will print confirmation: 'Connected to database successfully. Creating tables...' followed by 'Database tables created/updated successfully!'.

6. Step 5: Start the Web Server:
   Start the Flask development server by running:
   ```bash
   python app.py
   ```
   The Flask app will start, showing output:
   `* Running on http://127.0.0.1:5000` (Press CTRL+C to quit)

7. Step 6: Access the Application:
   Open a web browser and navigate to `http://127.0.0.1:5000` to access the Job Portal.

## 12. Screenshots & User Interface Layouts
### [Screenshot] Homepage View
*Displays the hero landing banner, core search filters, and a list of 6 featured jobs recently posted by recruiters. Includes clean global navigation links for candidate/recruiter login.*
> **Placeholder Note:** Add screenshot of 'Homepage View' here (dimensions: 16:9 ratio, centered).

### [Screenshot] User Login / Registration Interface
*Renders the authentication form with options to toggle between Candidate and Recruiter roles. Inputs are validated on submission.*
> **Placeholder Note:** Add screenshot of 'User Login / Registration Interface' here (dimensions: 16:9 ratio, centered).

### [Screenshot] Candidate Profile Portal & Dashboard
*Shows the logged-in candidate's dynamic interface, comprising sections for active applications (with tracking status), saved bookmarks, work experience history logs, and education log fields.*
> **Placeholder Note:** Add screenshot of 'Candidate Profile Portal & Dashboard' here (dimensions: 16:9 ratio, centered).

### [Screenshot] Job Details Page with dynamic Skill-Match Metric
*Displays the detailed requirements for a selected job posting, including job type, salary, location, and skills description. A dynamic scorecard displays the calculated skill match score (%), highlighting matching and missing skills.*
> **Placeholder Note:** Add screenshot of 'Job Details Page with dynamic Skill-Match Metric' here (dimensions: 16:9 ratio, centered).

### [Screenshot] Recruiter Management Hub
*Shows a list of jobs posted by the logged-in recruiter, showing key stats like applicant counts, and options to post or delete jobs.*
> **Placeholder Note:** Add screenshot of 'Recruiter Management Hub' here (dimensions: 16:9 ratio, centered).

### [Screenshot] Applicant Tracking Panel & Skills Filtering
*Displays the list of candidates who have applied for a selected job posting. Recruiters can download resumes, review social profiles, search candidate skills, and update applicant statuses ('Reviewed', 'Interviewing', 'Offered', 'Rejected').*
> **Placeholder Note:** Add screenshot of 'Applicant Tracking Panel & Skills Filtering' here (dimensions: 16:9 ratio, centered).

## 13. Technical Challenges Faced
During the design and implementation of the Job Portal Management System, several core challenges were encountered:

1. Dynamic Real-time Skill Matching:
   - Problem: Extracting and matching candidate skills with unstructured text in job requirements was difficult, as candidates write skills as lists (e.g., 'Python, Django') while jobs contain long narrative descriptions.
   - Solution: Designed a skill-match parser that maps technical terms to normalized keys, scanning the job title and descriptions to identify intersections and calculate a percentage score.

2. Database Bootstrap and Synchronization:
   - Problem: In a modular environment, database schemas can become out-of-sync when new tables are added (like profiles, education, and alerts).
   - Solution: Added robust schema migration checks within `database.py` and `app.py` startup routines to automatically create tables if they do not exist and insert missing fields to keep database schemas updated without data loss.

3. Secure Multi-format File Uploading:
   - Problem: Allowing public file uploads introduces security risks (like uploading scripts or overwriting files).
   - Solution: Implemented extension validation (restricting uploads to .pdf, .doc, and .docx), sanitized file names with a unique user-ID prefix (`resume_user_X_filename`), and saved files securely outside the web-accessible templates directory.

## 14. Future Scope
The current system provides a solid foundation, and the following features are planned for future versions:

1. AI-Powered Semantic Matcher: Integrate Natural Language Processing (NLP) model embeddings (like BERT) to match candidates based on contextual experience, rather than exact keyword intersections.
2. Built-in SMTP Email Alerts: Integrate automated email dispatch routines (using Flask-Mail or SMTP libraries) to send matching job alerts directly to candidates' email addresses on a daily or weekly schedule.
3. Secure Real-Time Chat System: Implement WebSockets (Flask-SocketIO) to enable direct messaging between recruiters and prospective candidates within the portal.
4. In-App Assessment Engine: Allow recruiters to assign coding challenges or multiple-choice questions to applicants, tracking results on the recruiter's applicant evaluation screen.

## 15. Conclusion
The Job Portal Management System successfully automates corporate recruitment and job application workflows. By utilizing a relational MySQL database and a Python-Flask backend, the system achieves a robust MVC architecture that separates candidate profile tracking, advanced job filtering, and recruiter applicant management.

Key features like the Dynamic Skill Match Scorecard provide actionable feedback for job seekers, while recruiter dashboards allow employers to filter applications and manage the hiring pipeline. The project demonstrates how standard web engineering principles and clean relational database structures can build secure, scalable solutions that streamline hiring.
