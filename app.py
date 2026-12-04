import os
import sqlite3
import re
from datetime import datetime

from flask import (
    Flask,
    render_template,
    request,
    flash,
    redirect,
    url_for,
    jsonify,
    send_from_directory,
)

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "akriti_das_portfolio_secret_key_2026"
)

# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DB_DIR = os.path.join(BASE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "portfolio.db")

DOCS_DIR = os.path.join(BASE_DIR, "static", "docs")

# Ensure database directory exists for local execution
try:
    os.makedirs(DB_DIR, exist_ok=True)
except Exception:
    pass


# ============================================================
# DATABASE
# ============================================================

def get_db_connection():
    """Establish connection to SQLite database with Row factory."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize database schema for storing contact messages."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            submitted_at DATETIME NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


# Initialize database
init_db()


# ============================================================
# PROFILE DATA
# ============================================================

PROFILE_DATA = {
    "name": "Akriti Das",

    "tagline": "B.Tech CSE | MBA Business Analytics",

    "bio": (
        "Business Analytics student with a strong technical foundation "
        "in Python, SQL, Flask, data analysis, and dashboard development, "
        "combining technology with business problem-solving."
    ),

    "profile_image": "images/profile.jpg",

    # Target roles
    "target_roles": [
        "Business Analyst",
        "Associate Business Analyst",
        "Business Analyst Trainee",
        "Data Analyst",
        "Business Intelligence Analyst",
        "Reporting Analyst",
        "MIS Analyst",
        "Management Trainee – Analytics",
    ],

    # Contact information
    # IMPORTANT: These must be plain URLs, NOT Markdown links.
    "contact": {
         "email": "Akritidas2720@gmail.com",
        "phone": "+91 9821339118",
        "location": "Delhi, India",
        "github": "https://github.com/AkritiDas",
        "linkedin": "https://www.linkedin.com/in/akritidas/",
        "codechef": "https://www.codechef.com/users/akritidas",
    },

    # ========================================================
    # EDUCATION
    # ========================================================

    "education": [
        {
            "degree": "MBA (Business Analytics)",
            "institution": "Amity University, Noida",
            "duration": "2025–2027",
            "status": "Currently Pursuing",
            "highlight": (
                "Specializing in business decision modeling, predictive "
                "analytics, visualization, and strategic data interpretation."
            ),
        },
        {
            "degree": "B.Tech – Computer Science Engineering",
            "institution": "Dronacharya Group of Institution, Greater Noida",
            "duration": "2020–2024",
            "status": "CGPA: 7.85/10",
            "highlight": (
                "Core CS coursework: Software Engineering, Data Structures, "
                "OOPs, Database Management Systems, Web Technologies."
            ),
        },
        {
            "degree": "Class XII (Senior Secondary)",
            "institution": "Saraswata Higher Secondary School, Anantapur, Odisha",
            "duration": "2017–2019",
            "status": "Percentage: 57.66%",
            "highlight": (
                "Science Stream (Physics, Chemistry, Mathematics, IT)."
            ),
        },
        {
            "degree": "Class X (Secondary)",
            "institution": "Kamalakanta High School, Kaunarpur, Odisha",
            "duration": "2017",
            "status": "Percentage: 76.66%",
            "highlight": "Board of Secondary Education, Odisha.",
        },
    ],

    # ========================================================
    # EXPERIENCE
    # ========================================================

    "experience": [
        {
            "role": "Research Internship",
            "organization": "IIIT Naya Raipur",
            "duration": "2 Months",
            "description": (
                "Engaged in hands-on research methodologies, leveraging "
                "Python programming for data evaluation, algorithm "
                "implementation, and experimental analysis."
            ),
            "skills": [
                "Python Programming",
                "Research Methodologies",
                "Team Collaboration",
                "Analytical Thinking",
                "Communication",
                "Quick Learning",
                "Adaptability",
                "Teamwork",
                "Attention to Detail",
            ],
        }
# pyrefly: ignore[parse-error]
{
    "role": "Technical Project Attendant",
    "organization": "Indian Institute of Technology (IIT) Delhi",
    "duration": "October 2026 – Present",
    "description": """
    • Perform manual software testing and validate Virtual Labs experiments 
      to identify bugs, ensure functionality, and improve overall software quality.

    • Develop and enhance website pages to improve website functionality, 
      user experience, and overall platform performance.

    • Collaborate with faculty members and project team members to manage 
      project activities, coordinate online and offline workshops, and 
      demonstrate experiments to students.

    • Maintain and manage project data, testing records, and documentation 
      using SQL, Microsoft Excel, and Google Sheets, ensuring data accuracy 
      and efficient reporting.
    """,
  
}
    ],

    # ========================================================
    # SKILLS
    # ========================================================

    "skills": {
        "programming": [
            "Python",
            "C",
            "SQL",
        ],

        "analytics": [
            "Microsoft Excel",
            "Power BI",
            "Tableau",
            "Power Query",
            "Power Pivot",
            "KPI Analysis",
            "Data Cleaning",
            "Data Interpretation",
            "Business Reporting",
            "Statistical Analysis",
            "Dashboard Development",
        ],

        "python_data": [
            "Pandas",
            "NumPy",
            "Matplotlib",
            "Flask",
            "REST APIs",
            "OOPs",
        ],

        "web": [
            "HTML",
            "CSS",
            "JavaScript",
            "Flask",
            "REST APIs",
        ],

        "database": [
            "SQL",
            "MySQL",
        ],

        "testing_sdlc": [
            "Manual Testing",
            "Test Case Design & Execution",
            "Bug/Defect Reporting",
            "Test Scenarios & Test Plans",
            "SDLC",
            "STLC",
            "Defect Life Cycle",
            "Regression Testing",
            "Retesting",
            "Smoke Testing",
            "Agile",
            "Scrum",
            "Jira (Basic)",
            "TestLink (Basic)",
            "Selenium WebDriver (Basic Concepts)",
        ],

        "tools": [
            "Antigravity IDE",
            "GitHub",
            "VS Code",
            "Windows",
            "Linux",
        ],
    },

    "featured_skills": [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Tableau",
        "Flask",
        "Data Analysis",
        "Business Analytics",
        "Dashboard Development",
    ],

    # ========================================================
    # PROJECTS
    # ========================================================

    "projects": [
        {
            "id": 1,
            "title": "Business Analytics Web Application",
            "priority": "Featured #1",
            "category": "web-analytics",
            "description": (
                "A Flask-based business analytics web application that "
                "allows users to upload business/sales datasets and "
                "perform analytical processing."
            ),
            "technologies": [
                "Python",
                "Flask",
                "SQL",
                "HTML",
                "CSS",
                "JavaScript",
            ],
            "features": [
                "CSV Dataset Upload & Validation",
                "Automated Data Cleaning & Processing",
                "KPI Calculation & Revenue Metrics",
                "SQL Analytics Engine Integration",
                "Interactive Dashboard Visualization",
                "Region-based Sales Filtering",
                "Downloadable Business Insights Reports",
            ],
            "github": "https://github.com/AkritiDas/Business-Analyst",
            "is_featured": True,
        },

        {
            "id": 2,
            "title": "Sales Performance Analytics Dashboard",
            "priority": "Featured #2",
            "category": "dashboards",
            "description": (
                "Analyzed sales data to identify revenue trends, "
                "top-performing product categories, and regional "
                "sales distribution."
            ),
            "technologies": [
                "Excel",
                "Power BI",
                "SQL",
            ],
            "features": [
                "Comprehensive Revenue & Profit Breakdown",
                "Regional Performance Clustering",
                "Real-time Executive KPI Tracking",
                "Product Demand & Margin Analysis",
                "Strategic Business Growth Recommendations",
            ],
            "github": "https://github.com/akritidas/sales-performance-dashboard",
            "is_featured": True,
        },

        {
            "id": 3,
            "title": "HR Attrition Analysis",
            "priority": "Featured #3",
            "category": "data-analysis",
            "description": (
                "Performed employee attrition analysis to identify "
                "key drivers of workforce turnover and attrition "
                "risk patterns."
            ),
            "technologies": [
                "Python",
                "Pandas",
                "Matplotlib",
                "Excel",
            ],
            "features": [
                "Departmental Turnover Rate Analysis",
                "Salary Band vs. Attrition Correlation",
                "Tenure & Work Experience Impact Evaluation",
                "Attrition Trend Identification",
                "Data-Driven Retention Recommendations",
            ],
            "github": "https://github.com/akritidas/hr-attrition-analysis",
            "is_featured": True,
        },

        {
            "id": 4,
            "title": "Marketing Campaign ROI Analysis",
            "priority": "Featured #4",
            "category": "data-analysis",
            "description": (
                "Evaluated digital marketing campaign performance "
                "across multiple channels using core business and "
                "financial metrics."
            ),
            "technologies": [
                "Excel",
                "Python",
                "NumPy",
            ],
            "features": [
                "Conversion Rate Optimization Metrics",
                "Customer Acquisition Cost (CAC) Calculation",
                "Return on Ad Spend (ROAS) Evaluation",
                "Multi-channel Performance Comparison",
                "Marketing Budget Allocation Recommendations",
            ],
            "github": "https://github.com/AkritiDas/Marketing-Campaign-ROI-Analysis",
            "is_featured": True,
        },

        {
            "id": 5,
            "title": (
                "An Advanced Technology of Rocket Launching: "
                "Leveraging Shamir Secret Sharing"
            ),
            "priority": "B.Tech Capstone Project",
            "category": "web-analytics",
            "description": (
                "Developed a secure secret-sharing web application "
                "for rocket launch authorization systems based on "
                "Shamir's Secret Sharing Scheme and Digital Signatures."
            ),
            "technologies": [
                "Python",
                "Flask",
                "HTML",
                "CSS",
                "Bootstrap",
            ],
            "features": [
                "Shamir's Secret Sharing Threshold Cryptography",
                "Digital Signature Algorithm (DSA) Verification",
                "Secure Multi-Party Secret Splitting & Reconstruction",
                "Role-Based Access Control Interface",
                "Cryptographic Integrity & Authorization Workflow",
            ],
            "github": "https://github.com/akritidas/rocket-launch-shamir-sharing",
            "is_featured": False,
        },

        {
            "id": 6,
            "title": "Semantic SVM: Text and Media Analyser",
            "priority": "B.Tech Research Project",
            "category": "data-analysis",
            "description": (
                "Built an interactive NLP and communication analyzer "
                "application for unstructured messaging history and "
                "media statistics."
            ),
            "technologies": [
                "Python",
                "Streamlit",
                "Matplotlib",
                "Pandas",
            ],
            "features": [
                "WhatsApp Conversation Log Parsing",
                "Message Count & Temporal Volume Trends",
                "Top Word Frequency & Cloud Generation",
                "Emoji Usage & Distribution Metrics",
                "User Engagement & Communication Pattern Insights",
            ],
            "github": "https://github.com/akritidas/semantic-svm-analyser",
            "is_featured": False,
        },
    ],

    # ========================================================
    # CERTIFICATIONS
    # ========================================================

    "certifications": [
        {
            "title": "Microsoft Edunet Foundation IR4.0 Foundation Course",
            "issuer": "Microsoft / Edunet Foundation",
            "domain": "Industry 4.0 & Digital Tech",
        },
        {
            "title": "Software Testing Tutorial",
            "issuer": "Great Learning",
            "domain": "Software Engineering & Testing",
        },
        {
            "title": "Manual Testing",
            "issuer": "Great Learning",
            "domain": "Quality Assurance & Test Lifecycle",
        },
        {
            "title": "AWS Cloud Practitioner Essentials",
            "issuer": "Amazon Web Services (AWS)",
            "domain": "Cloud Infrastructure",
        },
        {
            "title": "Microsoft Excel for Business Analytics",
            "issuer": "Analytics Specialization",
            "domain": "Data Analytics & Modeling",
        },
        {
            "title": "Python for Data Analysis",
            "issuer": "Data Science Fundamentals",
            "domain": "Programming & Data Processing",
        },
        {
            "title": "SQL for Data Analytics",
            "issuer": "Database Fundamentals",
            "domain": "Querying & Relational DB",
        },
        {
            "title": "Power BI Fundamentals",
            "issuer": "Business Intelligence",
            "domain": "Dashboarding & Visualizations",
        },
    ],
}


# ============================================================
# MAIN PORTFOLIO
# ============================================================

@app.route("/")
def index():
    """Main portfolio route."""
    image_full_path = os.path.join(
        BASE_DIR,
        "static",
        "images",
        "profile.jpg",
    )

    has_image = os.path.exists(image_full_path)

    return render_template(
        "index.html",
        profile=PROFILE_DATA,
        has_profile_image=has_image,
    )


# ============================================================
# SECTION ROUTES
# ============================================================

@app.route("/about")
def about():
    return redirect(url_for("index") + "#about")


@app.route("/skills")
def skills():
    return redirect(url_for("index") + "#skills")


@app.route("/projects")
def projects():
    return redirect(url_for("index") + "#projects")


@app.route("/experience")
def experience():
    return redirect(url_for("index") + "#experience")


@app.route("/education")
def education():
    return redirect(url_for("index") + "#education")


@app.route("/certifications")
def certifications():
    return redirect(url_for("index") + "#certifications")


# ============================================================
# PROFILE IMAGE UPLOAD
# ============================================================

@app.route("/upload-profile-image", methods=["POST"])
def upload_profile_image():
    """
    Allows profile photo replacement during local development.
    """

    if "profile_image" not in request.files:
        return jsonify({
            "status": "error",
            "message": "No image file provided.",
        }), 400

    file = request.files["profile_image"]

    if file.filename == "":
        return jsonify({
            "status": "error",
            "message": "No selected file.",
        }), 400

    allowed_extensions = {
        "png",
        "jpg",
        "jpeg",
        "webp",
        "gif",
    }

    ext = (
        file.filename.rsplit(".", 1)[-1].lower()
        if "." in file.filename
        else ""
    )

    if ext not in allowed_extensions:
        return jsonify({
            "status": "error",
            "message": (
                "Invalid image format. "
                "Allowed: PNG, JPG, JPEG, WEBP, GIF."
            ),
        }), 400

    try:
        images_dir = os.path.join(
            BASE_DIR,
            "static",
            "images",
        )

        os.makedirs(images_dir, exist_ok=True)

        target_path = os.path.join(
            images_dir,
            "profile.jpg",
        )

        file.save(target_path)

        return jsonify({
            "status": "success",
            "message": "Profile photograph updated successfully!",
            "image_url": url_for(
                "static",
                filename="images/profile.jpg",
            ),
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Failed to save image: {str(e)}",
        }), 500


# ============================================================
# RESUME
# ============================================================

@app.route("/resume")
def resume_view():
    """Dedicated web resume viewer page."""

    image_full_path = os.path.join(
        BASE_DIR,
        "static",
        "images",
        "profile.jpg",
    )

    has_image = os.path.exists(image_full_path)

    return render_template(
        "resume.html",
        profile=PROFILE_DATA,
        has_profile_image=has_image,
    )


@app.route("/download-resume")
def download_resume():
    """
    Serves resume.pdf from static/docs/.
    If the PDF does not exist, redirects to the web resume.
    """

    pdf_filename = "resume.pdf"

    pdf_path = os.path.join(
        DOCS_DIR,
        pdf_filename,
    )

    if os.path.exists(pdf_path):
        return send_from_directory(
            DOCS_DIR,
            pdf_filename,
            as_attachment=True,
            download_name="Akriti_Das_Resume.pdf",
        )

    flash(
        "PDF resume file will be downloaded once placed in "
        "static/docs/resume.pdf. Displaying web version.",
        "info",
    )

    return redirect(url_for("resume_view"))


# ============================================================
# CONTACT FORM
# ============================================================

@app.route("/contact", methods=["POST"])
def contact():
    """Contact form endpoint with validation and SQLite persistence."""

    # Detect AJAX request
    is_ajax = (
        request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or request.content_type == "application/json"
    )

    # Get submitted data
    if request.is_json:
        data = request.get_json(silent=True) or {}

        name = str(data.get("name", "")).strip()
        email = str(data.get("email", "")).strip()
        subject = str(data.get("subject", "")).strip()
        message = str(data.get("message", "")).strip()

    else:
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

    # ========================================================
    # VALIDATION
    # ========================================================

    errors = []

    if not name or len(name) < 2:
        errors.append("Please enter a valid full name.")

    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"

    if not email or not re.match(email_regex, email):
        errors.append("Please enter a valid email address.")

    if not subject or len(subject) < 3:
        errors.append(
            "Please enter a subject (minimum 3 characters)."
        )

    if not message or len(message) < 10:
        errors.append(
            "Please enter a detailed message (minimum 10 characters)."
        )

    # Return validation errors
    if errors:

        if is_ajax:
            return jsonify({
                "status": "error",
                "message": errors[0],
                "errors": errors,
            }), 400

        for err in errors:
            flash(err, "danger")

        return redirect(url_for("index") + "#contact")

    # ========================================================
    # SAVE MESSAGE
    # ========================================================

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO contact_messages
            (name, email, subject, message, submitted_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                name,
                email,
                subject,
                message,
                datetime.now(),
            ),
        )

        conn.commit()
        conn.close()

        success_msg = (
            f"Thank you, {name}! Your message has been received. "
            "Akriti will contact you shortly."
        )

        if is_ajax:
            return jsonify({
                "status": "success",
                "message": success_msg,
            }), 200

        flash(success_msg, "success")

        return redirect(url_for("index") + "#contact")

    except Exception as e:

        print("Contact form database error:", e)

        error_msg = (
            "An error occurred while saving your message. "
            "Please try again later."
        )

        if is_ajax:
            return jsonify({
                "status": "error",
                "message": error_msg,
            }), 500

        flash(error_msg, "danger")

        return redirect(url_for("index") + "#contact")


# ============================================================
# ADMIN MESSAGES
# ============================================================

@app.route("/admin/messages")
def admin_messages():
    """
    Local-development view for checking contact messages.
    """

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM contact_messages "
            "ORDER BY submitted_at DESC"
        )

        messages = cursor.fetchall()

        conn.close()

        return jsonify([
            dict(msg)
            for msg in messages
        ])

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000,
    )