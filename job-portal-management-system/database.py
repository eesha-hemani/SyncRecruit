import pymysql

def setup_database():
    try:
        # Connect to MySQL server first to create the database
        server_db = pymysql.connect(
            host="localhost",
            user="root",
            password="root"
        )
        server_cursor = server_db.cursor()
        server_cursor.execute("CREATE DATABASE IF NOT EXISTS jobportal")
        server_cursor.close()
        server_db.close()

        # Connect to the jobportal database
        db = pymysql.connect(
            host="localhost",
            user="root",
            password="root",
            database="jobportal",
            cursorclass=pymysql.cursors.DictCursor
        )
        cursor = db.cursor()

        print("Connected to database successfully. Creating tables...")

        # Create users table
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

        # Create companies table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS companies (
            company_id INT AUTO_INCREMENT PRIMARY KEY,
            company_name VARCHAR(200) NOT NULL,
            location VARCHAR(100),
            description TEXT
        )
        """)

        # Create jobs table — added experience_level and work_model columns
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

        # Add new columns to existing jobs table if they don't exist yet
        # (safe to run on existing databases)
        try:
            cursor.execute("ALTER TABLE jobs ADD COLUMN experience_level ENUM('Entry','Mid','Senior') DEFAULT 'Mid'")
        except Exception:
            pass  # Column already exists
        try:
            cursor.execute("ALTER TABLE jobs ADD COLUMN work_model ENUM('On-site','Remote','Hybrid') DEFAULT 'On-site'")
        except Exception:
            pass  # Column already exists

        # Create applications table — added status column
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

        # Add status column to existing applications table if it doesn't exist
        try:
            cursor.execute("ALTER TABLE applications ADD COLUMN status ENUM('New','Reviewed','Interviewing','Offered','Rejected') DEFAULT 'New'")
        except Exception:
            pass  # Column already exists

        # Create saved_jobs table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_jobs (
            saved_id INT AUTO_INCREMENT PRIMARY KEY,
            job_id INT NOT NULL,
            user_id INT NOT NULL,
            FOREIGN KEY (job_id) REFERENCES jobs(job_id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """)

        # NEW: Candidate profiles table (structured profile data)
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

        # NEW: Work experience table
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

        # NEW: Education table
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

        # NEW: Job alerts table (for email alert subscriptions)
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

        # NEW: Interview slots table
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
        print("Database tables created/updated successfully!")

    except pymysql.MySQLError as e:
        print(f"Error connecting to MySQL: {e}")
    finally:
        if 'db' in locals() and db.open:
            cursor.close()
            db.close()

if __name__ == '__main__':
    setup_database()