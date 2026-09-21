import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

# Target PDF path
pdf_path = os.path.join(os.path.dirname(__file__), 'static', 'docs', 'resume.pdf')
os.makedirs(os.path.dirname(pdf_path), exist_ok=True)

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=letter,
    rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'DocTitle',
    fontName='Helvetica-Bold',
    fontSize=22,
    leading=26,
    textColor=colors.HexColor('#0a1128')
)

subtitle_style = ParagraphStyle(
    'DocSubTitle',
    fontName='Helvetica-Bold',
    fontSize=12,
    leading=15,
    textColor=colors.HexColor('#2563eb')
)

contact_style = ParagraphStyle(
    'DocContact',
    fontName='Helvetica',
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#475569')
)

sec_heading = ParagraphStyle(
    'SecHeading',
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=14,
    textColor=colors.HexColor('#0a1128'),
    spaceBefore=8,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'BodyText',
    fontName='Helvetica',
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#1e293b')
)

body_bold = ParagraphStyle(
    'BodyBold',
    fontName='Helvetica-Bold',
    fontSize=9,
    leading=12,
    textColor=colors.HexColor('#0a1128')
)

story = []

# Header
story.append(Paragraph('AKRITI DAS', title_style))
story.append(Paragraph('B.Tech CSE | MBA in Business Analytics', subtitle_style))
story.append(Spacer(1, 4))
story.append(Paragraph('Email: Akritidas2720@gmail.com | Phone: +91 9821339118 | Location: Delhi, India<br/>GitHub: github.com/AkritiDas | LinkedIn: linkedin.com/in/akriti-das', contact_style))
story.append(Spacer(1, 6))
story.append(HRFlowable(width='100%', thickness=1.5, color=colors.HexColor('#2563eb'), spaceBefore=2, spaceAfter=8))

# Summary
story.append(Paragraph('PROFESSIONAL SUMMARY & TARGET ROLES', sec_heading))
story.append(Paragraph('Business Analytics MBA student with a strong B.Tech Computer Science Engineering foundation. Skilled in Python, SQL, Power BI, Tableau, Excel analytics, and Flask web applications.<br/><b>Target Roles:</b> Business Analyst Trainee | Associate Business Analyst | Business Advisory Analyst | Business Analyst (0–1 yrs) | Management Trainee – Analytics | Business/Data Analyst | Reporting Analyst | MIS Analyst | Operations Analyst', body_style))
story.append(Spacer(1, 6))

# Technical Skills
story.append(Paragraph('TECHNICAL SKILLS', sec_heading))
skills_data = [
    [Paragraph('<b>Programming:</b>', body_style), Paragraph('Python, C, SQL', body_style)],
    [Paragraph('<b>Analytics & BI:</b>', body_style), Paragraph('Microsoft Excel, Power BI, Tableau, Power Query, Power Pivot, KPI Analysis, Data Cleaning', body_style)],
    [Paragraph('<b>Python / Data:</b>', body_style), Paragraph('Pandas, NumPy, Matplotlib, Flask, REST APIs, OOPs', body_style)],
    [Paragraph('<b>Testing & SDLC:</b>', body_style), Paragraph('Manual Testing, Test Case Execution, SDLC, STLC, Agile, Jira (Basic), Selenium (Basic)', body_style)],
    [Paragraph('<b>Tools & OS:</b>', body_style), Paragraph('Antigravity IDE, GitHub, VS Code, Windows, Linux', body_style)]
]
t_skills = Table(skills_data, colWidths=[1.3*inch, 5.7*inch])
t_skills.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ('TOPPADDING', (0,0), (-1,-1), 2),
]))
story.append(t_skills)
story.append(Spacer(1, 6))

# Projects
story.append(Paragraph('FEATURED PROJECTS', sec_heading))

projects = [
    ('Business Analytics Web Application', 'Python, Flask, SQL, HTML, CSS, JS', 'Built Flask business analytics app with CSV upload, data validation, KPI metrics, SQL engine & interactive dashboard. Repo: github.com/AkritiDas/Business-Analyst'),
    ('Sales Performance Analytics Dashboard', 'Excel, Power BI, SQL', 'Analyzed revenue trends, top products, and regional sales performance for executive decision-making.'),
    ('HR Attrition Analysis', 'Python/Pandas, Excel', 'Evaluated workforce turnover drivers across department, salary band, and experience metrics to improve retention.'),
    ('Marketing Campaign ROI Analysis', 'Excel, Python', 'Calculated Conversion Rate, CAC, ROAS, and multi-channel ROI to optimize marketing budget allocation.')
]

for ptitle, ptech, pdesc in projects:
    story.append(Paragraph(f'<b>{ptitle}</b> | <i>{ptech}</i>', body_bold))
    story.append(Paragraph(f'• {pdesc}', body_style))
    story.append(Spacer(1, 3))

story.append(Spacer(1, 4))

# Experience
story.append(Paragraph('PRACTICAL EXPERIENCE', sec_heading))
story.append(Paragraph('<b>IIIT Naya Raipur</b> — Research Internship (2 Months)', body_bold))
story.append(Paragraph('• Applied Python programming for data evaluation, research methodologies, and algorithm analysis in a collaborative team environment.', body_style))
story.append(Spacer(1, 6))

# Education
story.append(Paragraph('EDUCATION', sec_heading))
edu_data = [
    [Paragraph('<b>MBA (Business Analytics)</b>', body_bold), Paragraph('Amity University, Noida', body_style), Paragraph('2025–2027 (Pursuing)', body_style)],
    [Paragraph('<b>B.Tech – Computer Science Engineering</b>', body_bold), Paragraph('Dronacharya Group of Institution', body_style), Paragraph('2020–2024 (CGPA: 7.85/10)', body_style)],
    [Paragraph('<b>Class XII (Senior Secondary)</b>', body_style), Paragraph('Saraswata Higher Secondary School', body_style), Paragraph('2017–2019 (57.66%)', body_style)],
    [Paragraph('<b>Class X (Secondary)</b>', body_style), Paragraph('Kamalakanta High School', body_style), Paragraph('2017 (76.66%)', body_style)]
]
t_edu = Table(edu_data, colWidths=[2.8*inch, 2.7*inch, 1.5*inch])
t_edu.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ('TOPPADDING', (0,0), (-1,-1), 2),
]))
story.append(t_edu)
story.append(Spacer(1, 6))

# Certifications
story.append(Paragraph('CERTIFICATIONS', sec_heading))
cert_text = 'Microsoft Edunet IR4.0 • Software Testing (Great Learning) • Manual Testing (Great Learning) • AWS Cloud Practitioner Essentials • Microsoft Excel for Business Analytics • Python for Data Analysis • SQL for Data Analytics • Power BI Fundamentals'
story.append(Paragraph(cert_text, body_style))

# Build document
doc.build(story)
print(f'PDF resume generated successfully at {pdf_path}! Size: {os.path.getsize(pdf_path)} bytes')
