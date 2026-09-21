# Akriti Das - Personal Portfolio Web Application

A modern, professional, recruiter-friendly Flask portfolio website for **Akriti Das**, highlighting a dual specialization in **B.Tech Computer Science Engineering** and **MBA in Business Analytics**.

Designed specifically for targeting **Business Analyst**, **Data Analyst**, and **Business/Data Analytics** roles.

---

## 🚀 Key Features

- **Flask Backend & Jinja2 Templates**: Clean modular structure with dynamic template rendering.
- **SQLite Database Integration**: Contact messages safely stored in `database/portfolio.db` with input validation and anti-SQL-injection parameterization.
- **Modern UI Design System**:
  - Light & Dark mode toggle with local storage persistence.
  - Glassmorphic UI cards, smooth scroll animations, micro-hover interactions.
  - Visual highlighting on key recruiter skills (`Python`, `SQL`, `Excel`, `Power BI`, `Tableau`, `Flask`, `Data Analysis`, `Business Analytics`, `Dashboard Development`).
- **Interactive Project Showcase**: Filter projects by domain (Web Analytics & Apps, Dashboards & BI, Data Analysis & ROI) with direct links to GitHub repositories.
- **Resume Viewer & Downloader**: Printable interactive web resume at `/resume` and direct PDF download route at `/download-resume`.
- **Responsive Layout**: Mobile drawer navigation and fluid desktop grid layout built with vanilla CSS.

---

## 📂 Project Structure

```
Portfolio/
│
├── app.py                      # Main Flask application (routes, DB init, profile data)
├── requirements.txt            # Python dependencies (Flask, Gunicorn, etc.)
├── README.md                   # Complete documentation & deployment guide
│
├── database/
│   └── portfolio.db            # SQLite database (auto-created on app startup)
│
├── static/
│   ├── css/
│   │   └── style.css           # Modern dark/light CSS design system
│   ├── js/
│   │   └── script.js           # Interactive UX (theme switcher, mobile drawer, AJAX contact form)
│   ├── images/                 # Image assets (avatar, project thumbnails)
│   └── docs/
│       └── resume.pdf          # Place your final PDF resume here!
│
└── templates/
    ├── base.html               # Base Jinja2 layout (Navbar, Footer, Toasts)
    ├── index.html              # Main single-page portfolio layout
    └── resume.html             # Printable recruiter web resume page
```

---

## 🛠️ Local Setup & Execution Guide

### Prerequisites
- Python 3.8 or higher installed on your system.

### Step 1: Clone or Navigate to the Project Directory
Open PowerShell / Command Prompt / Terminal and navigate to the project directory:
```bash
cd Portfolio
```

### Step 2: Create and Activate a Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Required Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Flask Application
```bash
python app.py
```
*The app will automatically initialize `database/portfolio.db` and start a local server at:*
**`http://127.0.0.1:5000/`**

---

## 📷 Interactive Click-to-Upload Profile Photograph

You can upload or change your profile photograph directly from your web browser!

1. Open your portfolio in Microsoft Edge or Chrome (`http://127.0.0.1:5000`).
2. Hover over the profile picture avatar on the main page.
3. Click on **"Change Photo"** (or click anywhere on the profile picture).
4. Select your photo file (JPG, PNG, or WEBP) from your computer.
5. The image will upload live, save directly to `static/images/profile.jpg`, and refresh instantly on your screen!

---

## 📄 Placing Your PDF Resume

To enable direct PDF downloads when visitors click the **"Download Resume"** button:
1. Export/Convert your master CV into a PDF file named **`resume.pdf`**.
2. Copy **`resume.pdf`** into the folder:
   ```
   static/docs/resume.pdf
   ```
3. When `static/docs/resume.pdf` exists, the `/download-resume` route will automatically serve the PDF file. If the file is not yet placed, it redirects to the clean web resume view (`/resume`).

---

## 🔗 Updating GitHub Repository & Social Links

In `app.py`, locate the `PROFILE_DATA` dictionary to update your actual profile URLs:
- **LinkedIn**: `profile.contact.linkedin`
- **GitHub**: `profile.contact.github`
- **CodeChef**: `profile.contact.codechef`
- **Project Repositories**: Update each project's `"github"` key in `PROFILE_DATA["projects"]` with your exact repository URLs.

---

## 🗄️ Database Setup (SQLite & MySQL)

### SQLite (Default)
SQLite is pre-configured and zero-config. When `app.py` runs, it creates `portfolio.db` inside the `database/` folder and creates the `contact_messages` table:
```sql
CREATE TABLE IF NOT EXISTS contact_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    subject TEXT NOT NULL,
    message TEXT NOT NULL,
    submitted_at DATETIME NOT NULL
);
```

### Option for MySQL Production Database
If you prefer using MySQL on production (e.g., MySQL Workbench or AWS RDS):
1. Install `mysql-connector-python`:
   ```bash
   pip install mysql-connector-python
   ```
2. Replace `get_db_connection()` in `app.py` with:
   ```python
   import mysql.connector

   def get_db_connection():
       return mysql.connector.connect(
           host="localhost",
           user="your_mysql_user",
           password="your_mysql_password",
           database="portfolio_db"
       )
   ```

---

## 🌐 Production Deployment Guide

### Deployment Option A: Render (Free Tier)
1. Push your repository to GitHub.
2. Log in to [Render](https://render.com) and click **New > Web Service**.
3. Connect your GitHub repository.
4. Set the following parameters:
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Click **Deploy Web Service**.

### Deployment Option B: PythonAnywhere (Free Tier)
1. Create a free account on [PythonAnywhere](https://www.pythonanywhere.com/).
2. Open a Bash console and clone your GitHub repository:
   ```bash
   git clone https://github.com/your-username/Portfolio.git
   ```
3. Create a virtual environment and install dependencies.
4. Under the **Web** tab, set up a Web App choosing **Flask** and set the WSGI configuration path pointing to `app.py`.
5. Reload your PythonAnywhere app!

---

## 📜 Copyright & License

© 2026 Akriti Das. Portfolio website created for professional recruiter representation.
