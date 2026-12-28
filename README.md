# 🎓 PlacementAI – Intelligent Placement Prediction & Career Guidance System

<p align="center">
  <strong>An ML-powered platform for placement prediction, skill assessment, and personalised career development.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Flask-3.x-black?logo=flask" />
  <img src="https://img.shields.io/badge/Machine%20Learning-scikit--learn-orange" />
  <img src="https://img.shields.io/badge/Database-MySQL-blue?logo=mysql" />
  <img src="https://img.shields.io/badge/Frontend-Bootstrap%205-purple?logo=bootstrap" />
  <img src="https://img.shields.io/badge/Project-Academic-success" />
</p>

---

## 📌 Overview

**PlacementAI** is an intelligent placement prediction and career guidance web application designed to help engineering students evaluate their placement readiness and make informed career decisions.

The platform combines Machine Learning, academic performance analysis, domain-specific assessments, and resume evaluation to generate personalised placement insights.

Students can assess their current skill levels, understand their strengths and weaknesses, explore suitable career opportunities, and follow a structured career development roadmap.

Rather than providing only a placement prediction, PlacementAI aims to bridge the gap between a student's current capabilities and industry expectations.

## 🎯 Project Objectives

- Predict placement outcomes using Machine Learning algorithms.
- Evaluate students based on academic performance and technical skills.
- Assess aptitude, technical knowledge, and communication abilities.
- Analyse resume compatibility using an ATS-based scoring mechanism.
- Identify skill gaps and recommend improvement areas.
- Suggest suitable job roles based on selected career domains.
- Recommend relevant learning resources and courses.
- Generate personalised 30-60-90 day career development roadmaps.
- Provide administrators with student performance analytics.

## ✨ Key Features

### 👨‍🎓 1. Student Management
- Secure student registration and login.
- Password hashing using Werkzeug.
- Personalised student dashboard.
- Academic profile management.
- Individual placement assessment history.

### 📚 2. Academic Performance Analysis
Students can provide their academic information:

- 10th standard percentage.
- 12th standard percentage.
- Undergraduate CGPA.
- Number of active backlogs.
- Preferred career domain.

The system incorporates academic information into its placement-readiness assessment.

### 🧠 3. Domain-Based Assessment

An integrated quiz module evaluates students across three major categories:

| Assessment | Evaluation |
|---|---|
| Aptitude | Logical reasoning, quantitative aptitude and problem-solving |
| Technical | Domain-specific technical knowledge |
| Communication | Verbal and written communication skills |

**Quiz functionality:**
- 30 questions per assessment.
- Domain-specific technical questions.
- 30-minute countdown timer.
- Automatic score calculation.
- Performance analysis.

### 📄 4. Resume Analysis & ATS Scoring

Students can upload their resumes in PDF format.

The resume analysis module:
- Extracts text from PDF documents.
- Identifies relevant skills and keywords.
- Evaluates resume content against ATS-oriented criteria.
- Generates a compatibility score between 0 and 100.
- Helps students identify potential resume improvement areas.

### 🤖 5. Machine Learning-Based Placement Prediction

PlacementAI uses multiple classification algorithms to estimate student placement outcomes.

**Algorithms implemented:**

| Algorithm | Purpose |
|---|---|
| Logistic Regression | Baseline classification |
| Decision Tree | Rule-based classification |
| Random Forest | Ensemble-based prediction |
| Gradient Boosting | Sequential ensemble learning |
| Support Vector Machine | Classification using decision boundaries |

The models are evaluated using classification metrics, with the best-performing model selected based on F1-score.

**Prediction output:**
- Predicted placement status.
- Prediction confidence.
- Placement readiness score.
- Model comparison results.

### 📊 6. Skill Gap Analysis

The system analyses performance across different skill categories and highlights areas requiring improvement.

Assessment dimensions include:
- Aptitude.
- Technical knowledge.
- Communication.
- Resume compatibility.
- Academic performance.

Interactive radar charts help students understand their current performance profile.

### 💼 7. Career & Job Role Recommendations

Based on the student's selected domain and assessment results, the platform provides relevant career suggestions.

Example domains:
- Data Science.
- Artificial Intelligence and Machine Learning.
- Software Development.
- Web Development.
- Data Analytics.
- Cybersecurity.

Recommendations are intended to help students explore career paths aligned with their interests and skills.

### 📖 8. Course Recommendations

The platform provides learning-resource suggestions, including free and paid courses, to support continuous skill development.

### 🗓️ 9. Personalised Career Roadmap

A structured 90-day improvement plan is generated to guide students through their career preparation.

| Timeline | Focus Area |
|---|---|
| Days 1–30 | Strengthen fundamentals and address identified skill gaps |
| Days 31–60 | Develop practical skills and complete relevant projects |
| Days 61–90 | Improve interview readiness, resume quality and placement preparation |

### 🛡️ 10. Admin Dashboard

The administrative module provides an overview of student placement assessments.

Features include:
- Student summary table.
- Placement statistics.
- Performance analytics.
- Interactive charts.
- Student assessment overview.

---

## 🏗️ System Architecture

The application follows a modular architecture separating the presentation layer, application logic, database operations, and machine learning components.

```text
                 STUDENT / ADMIN
                        |
                        v
                FLASK WEB APPLICATION
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
      Student       Assessment     Admin
     Management       Module      Dashboard
          |             |
          |       +-----+------+
          |       |            |
          |       v            v
          |    Resume       Quiz Engine
          |    Analysis
          |       |            |
          +-------+------------+
                  |
                  v
           FEATURE ENGINEERING
                  |
                  v
          MACHINE LEARNING ENGINE
                  |
       +----------+----------+
       |          |          |
       v          v          v
   Prediction  Skill Gap   Career
               Analysis   Guidance
                  |
                  v
             MYSQL DATABASE
```

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Programming Language | Python 3.10+ |
| Backend Framework | Flask 3.x |
| Machine Learning | Scikit-learn |
| Data Processing | NumPy, Pandas |
| Model Persistence | Joblib / Pickle |
| Database | MySQL 8.x |
| PDF Processing | PyMuPDF |
| Frontend | HTML5, CSS3, Bootstrap 5.3 |
| JavaScript Libraries | Chart.js 4 |
| Icons | Font Awesome 6 |
| Authentication | Werkzeug Security |
| Template Engine | Jinja2 |

## 📁 Project Structure

```text
PlacementAI/
│
├── app.py
├── database.py
├── prediction.py
├── generate_dataset.py
├── model_training.py
├── requirements.txt
├── schema.sql
├── .env.example
├── README.md
│
├── models/
│   ├── trained_model.pkl
│   ├── all_models.pkl
│   ├── scaler.pkl
│   ├── label_encoder.pkl
│   └── feature_names.pkl
│
├── questions/
│   ├── communication.json
│   ├── aptitude/
│   └── technical/
│
├── data/
│   └── domains.json
│
├── dataset/
│   └── placement_data.csv
│
├── utils/
│   ├── resume_parser.py
│   ├── ats_score.py
│   ├── resume.py
│   └── __init__.py
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── registration.html
│   ├── dashboard.html
│   ├── academic.html
│   ├── quiz_setup.html
│   ├── quiz.html
│   ├── resume.html
│   ├── result.html
│   ├── admin_login.html
│   └── admin_dashboard.html
│
└── static/
    └── css/
        └── style.css
```

## ⚙️ Installation & Setup

### Prerequisites

Ensure the following software is installed:

- Python 3.10 or above.
- MySQL Server 8.x.
- MySQL command-line client.
- Git (optional).

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PlacementAI
```

Alternatively, download the repository ZIP and extract it.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure MySQL Database

Start your MySQL server and execute:

```bash
mysql -u root -p < schema.sql
```

This initializes the `placement_db` database and its required tables.

### Step 5: Configure Environment Variables

Create a `.env` file using the example configuration:

```bash
cp .env.example .env
```

On Windows, you can also manually copy `.env.example` and rename the copy to `.env`.

Configure the required values:

```env
SECRET_KEY=your_secure_secret_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=placement_db
```

Use your actual MySQL credentials. Never commit your `.env` file to GitHub.

### Step 6: Generate Dataset and Train Models

For first-time setup:

```bash
python generate_dataset.py
python model_training.py
```

This generates the training dataset and trains the supported classification algorithms.

The trained models and associated preprocessing objects are saved in the `models/` directory.

If valid pre-trained model files are already included, verify their compatibility before deciding to skip training.

### Step 7: Start the Application

```bash
python app.py
```

Open your browser:

**http://127.0.0.1:5000**

---

## 🔐 Authentication & Access

### Student Access

1. Open the application.
2. Navigate to the registration page.
3. Create a student account.
4. Log in using your credentials.
5. Complete your academic profile.
6. Start your placement assessment.

### Admin Access

The application includes a separate administrator login.

The default administrator account must be configured through the database schema or manually updated using a securely generated password hash.

Generate a password hash:

```python
from werkzeug.security import generate_password_hash

password_hash = generate_password_hash("your_password")
print(password_hash)
```

Update the database:

```sql
UPDATE admins
SET password = '<GENERATED_PASSWORD_HASH>'
WHERE username = 'admin';
```

**Security note:** Change any default credentials before deployment. Do not expose administrator credentials in public repositories.

---

## 🧮 Machine Learning Methodology

### Input Features

The prediction engine uses academic, assessment, resume and domain-related information.

| Feature | Description |
|---|---|
| 10th Percentage | Secondary education performance |
| 12th Percentage | Higher secondary performance |
| CGPA | Undergraduate academic performance |
| Backlogs | Active academic backlogs |
| Aptitude Score | Aptitude assessment score |
| Technical Score | Technical assessment score |
| Communication Score | Communication assessment score |
| Resume ATS Score | Resume compatibility score |
| Domain | Selected career domain |
| Academic Score | Derived academic performance feature |
| Skill Score | Derived skill performance feature |
| Backlog Penalty | Backlog-related indicator |

### Model Training Workflow

```text
Dataset Generation
       |
       v
Data Preprocessing
       |
       v
Feature Engineering
       |
       v
Train-Test Split
       |
       v
Feature Scaling / Encoding
       |
       v
Train Multiple ML Models
       |
       v
Evaluate Model Performance
       |
       v
Select Best Model Using F1-Score
       |
       v
Save Trained Model
       |
       v
Placement Prediction
```

### Evaluation Metrics

The model evaluation process considers:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion matrix.

**Important:** Since the project supports synthetic dataset generation, prediction results should be interpreted as educational estimates, not guaranteed real-world placement outcomes. Model performance on synthetic data does not establish real-world predictive validity.

---

## 🧪 Sample Student Input

| Parameter | Sample Value |
|---|---:|
| 10th Percentage | 85% |
| 12th Percentage | 78% |
| CGPA | 7.5 |
| Active Backlogs | 0 |
| Preferred Domain | Data Science |
| Aptitude Score | Calculated through quiz |
| Technical Score | Calculated through quiz |
| Communication Score | Calculated through quiz |
| Resume ATS Score | Calculated through resume analysis |

---

## 📈 Expected Application Workflow

```text
Student Registration
        |
        v
Student Login
        |
        v
Academic Profile Completion
        |
        v
Career Domain Selection
        |
        v
Domain-Based Assessment
        |
        v
Resume Upload & Analysis
        |
        v
ML-Based Placement Prediction
        |
        v
Placement Readiness Report
        |
        v
Skill Gap Analysis
        |
        v
Job Role & Course Recommendations
        |
        v
Personalised 90-Day Roadmap
```

## ⚠️ Limitations

- Prediction quality depends on the quality and representativeness of the training dataset.
- Synthetic training data may not capture actual recruitment patterns.
- ATS scoring is an indicative compatibility assessment and not an official ATS evaluation.
- Career recommendations are guidance suggestions and should not be considered guaranteed employment opportunities.
- Real-world validation with verified historical placement data is necessary before using the model for consequential decisions.

## 🚀 Future Enhancements

Potential improvements include:

- Integration with verified university placement datasets.
- Advanced ensemble and explainable AI models.
- SHAP-based prediction explanations.
- Real-time job-market and skill-demand analysis.
- AI-powered resume improvement suggestions.
- Integration with job portals and internship platforms.
- Automated interview preparation.
- Student progress tracking and performance history.
- Cloud deployment and scalable database infrastructure.

## 🎓 Academic Information

| Field | Details |
|---|---|
| Project Name | PlacementAI |
| Project Category | Machine Learning / Web Application |
| Academic Level | B.Tech / B.E. Final Year Project |
| University Context | Anna University |
| Application Type | Placement Prediction & Career Guidance |
| Domain | Artificial Intelligence and Machine Learning |

## 🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test the modifications.
5. Submit a pull request with a clear description.

## 📄 License

This project is intended for educational and academic purposes.

Add an appropriate open-source license file if you intend to permit public reuse, modification or redistribution.

---

<p align="center">
  <strong>PlacementAI</strong><br>
  Turning Student Potential into Career Readiness 🚀
</p>