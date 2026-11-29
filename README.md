# PathPilot AI
### An AI-Powered Career Discovery and Development Platform

**Transforming career aspirations into structured, personalised learning journeys.**

PathPilot AI is an intelligent career development platform designed to help students and aspiring technology professionals identify suitable career opportunities, understand their existing skill sets, discover skill gaps, and build structured learning journeys towards their professional goals.

Powered by Google's Gemini AI, PathPilot AI combines personalised career recommendations, AI-driven skill gap analysis, practical project suggestions, and learning progress tracking within a unified platform.

The platform aims to bridge the gap between academic knowledge and industry-oriented career preparation by helping learners understand what to learn, why to learn it, and how to apply their knowledge through practical projects.

---

## Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Our Solution](#-our-solution)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [AI Integration](#-ai-integration)
- [Technology Stack](#-technology-stack)
- [System Architecture](#-system-architecture)
- [Database Design](#-database-design)
- [Installation and Setup](#-installation-and-setup)
- [Project Structure](#-project-structure)
- [Security Considerations](#-security-considerations)
- [Future Enhancements](#-future-enhancements)
- [Demo](#-demo)
- [Hackathon Information](#-hackathon-information)

---

## 1. Overview

Choosing a technology career can be challenging, particularly for students who are unsure about which career path matches their interests, academic background, and existing technical skills.

Even when learners identify a career they wish to pursue, they may struggle to understand the skills required, determine what they are missing, organise their learning activities, and gain practical experience.

PathPilot AI addresses these challenges through an AI-powered career development experience.

The platform provides a personalised environment where users can:

- Explore different technology career opportunities.
- Receive AI-generated career recommendations based on their profiles.
- Identify existing and missing skills for selected career paths.
- Generate personalised learning roadmaps.
- Discover practical projects to strengthen their technical knowledge.
- Save multiple learning journeys.
- Track task completion and monitor learning progress.

**Core Objective:** To make technology career planning more structured, personalised, practical, and accessible.

---

## 2. Problem Statement

Students and aspiring technology professionals frequently encounter difficulties when planning their careers.

Some of the major challenges include:

1. **Career Uncertainty:** Learners may not know which technology career aligns with their educational background, interests, and aspirations.

2. **Lack of Skill Awareness:** Students often have difficulty evaluating their existing technical skills against the requirements of their desired career.

3. **Unclear Learning Direction:** Without a structured learning plan, learners may struggle to prioritise topics and organise their preparation.

4. **Limited Practical Exposure:** Understanding theoretical concepts alone is insufficient. Learners need practical projects to demonstrate their technical capabilities.

5. **Lack of Progress Tracking:** Without a centralised system, learners may find it difficult to monitor completed activities and maintain consistency.

PathPilot AI brings these career development activities together in one platform.

---

## 3. Our Solution

PathPilot AI provides an integrated career development workflow supported by artificial intelligence.

Instead of offering generic career suggestions, the platform uses the learner's profile information, educational background, technical skills, interests, career goals, and learning preferences to generate relevant recommendations.

The solution follows five major stages:

1. **Discover:** Explore technology career paths and identify potential opportunities.
2. **Analyse:** Understand existing skills and identify areas requiring improvement.
3. **Plan:** Generate a personalised learning roadmap aligned with career objectives.
4. **Build:** Explore practical projects that help strengthen technical knowledge.
5. **Track:** Monitor learning activities and measure progress through a personalised dashboard.

---

## 4. Key Features

### 4.1 User Registration and Authentication

PathPilot AI provides a user authentication system that allows learners to create individual accounts and access their personal career development environment.

Key capabilities:

- User registration.
- Secure password hashing.
- User login and session management.
- Personalised access to saved learning information.

### 4.2 Adaptive Student Onboarding

The onboarding process collects information required to understand each learner's background and career aspirations.

The onboarding workflow captures:

- Educational qualification and academic background.
- Current education or professional status.
- Degree and institution information.
- Years of experience.
- Existing technical skills.
- Areas of interest.
- Career goals and professional aspirations.
- Available weekly learning hours.
- Preferred learning approaches.

This information forms the foundation for personalised AI-generated recommendations.

### 4.3 Career Exploration

The Career Explorer provides a catalogue of technology-oriented career opportunities.

The platform currently includes career paths such as:

- Artificial Intelligence Engineer
- Machine Learning Engineer
- Data Scientist
- Data Analyst
- Software Developer
- Web Developer
- Mobile Application Developer
- Cybersecurity Analyst
- Cloud Engineer
- UI/UX Designer
- Bioinformatics Specialist
- FinTech Analyst

Learners can explore different career directions and request AI-generated recommendations.

### 4.4 AI-Powered Career Recommendations

PathPilot AI uses Google's Gemini AI to analyse learner profiles and identify suitable career opportunities.

The recommendation process considers:

- Academic background.
- Existing technical skills.
- Personal interests.
- Career aspirations.
- Learning preferences.

The AI generates three career recommendations with supporting information, including:

- Career suitability explanation.
- Relevant existing skills.
- Skills that need improvement.
- Suggested next steps.

The recommendations are designed to provide learners with a clearer understanding of potential technology career paths.

### 4.5 AI-Powered Skill Gap Analysis

Understanding the difference between existing capabilities and career requirements is an important part of career preparation.

PathPilot AI analyses the learner's self-reported skills against the relevant career skill requirements.

The analysis presents:

- **Existing Skills:** Skills already identified in the learner's profile.
- **Missing Skills:** Skills that should be developed for the selected career.
- **Recommended Next Step:** An actionable direction to help the learner begin improving their skill set.

This feature helps learners understand their current position and identify areas for improvement.

*Note: The current implementation uses profile-based, self-reported skills rather than a formal proficiency examination.*

### 4.6 Personalised AI Learning Roadmaps

PathPilot AI generates structured learning roadmaps using Gemini AI.

Each roadmap is tailored using the learner's profile, selected career direction, identified skill gaps, and available learning time.

Generated roadmaps include:

- Learning phases.
- Weekly learning objectives.
- Skills to develop.
- Actionable learning tasks.
- Practical project activities.

The roadmap is saved to the database so learners can revisit their learning plans whenever required.

Learners can also maintain multiple saved learning journeys.

### 4.7 AI-Powered Project Recommendations

Practical implementation is essential for developing technical confidence and building a portfolio.

PathPilot AI generates four project recommendations for a selected career path.

Each recommendation includes:

- Project title.
- Difficulty level.
- Project description.
- Relevant technical skills.
- Suggested tools and technologies.
- Expected deliverables.

The recommendations cover different difficulty levels, helping learners progressively strengthen their practical knowledge.

### 4.8 Learning Progress Dashboard

The My Learning Journey dashboard allows users to manage and monitor their saved learning roadmaps.

The dashboard provides:

- Overview of saved learning journeys.
- Total roadmap count.
- Learning task statistics.
- Completed and pending task counts.
- Individual roadmap progress.
- Task completion tracking.

Learners can mark tasks as completed and monitor their progress through dynamically updated dashboard statistics.

Progress information is persisted in the database, allowing users to return to their learning journeys later.

---

## 5. How It Works

The PathPilot AI workflow is organised around the following process:

| Stage | Process | Outcome |
|---|---|---|
| 01 | User Registration | Individual learner account |
| 02 | Student Onboarding | Personalised learner profile |
| 03 | Career Exploration | Discover relevant career paths |
| 04 | AI Career Analysis | Three personalised recommendations |
| 05 | Skill Gap Analysis | Existing and missing skills |
| 06 | Roadmap Generation | Structured learning plan |
| 07 | Project Discovery | Four practical project recommendations |
| 08 | Progress Tracking | Monitor completed learning activities |

This workflow connects career discovery, skill development, practical implementation, and progress monitoring within a single application.

---

## 6. AI Integration

Artificial intelligence is a central component of PathPilot AI rather than an additional feature.

The platform integrates Google's Gemini API through a dedicated backend AI service.

### AI-Powered Functionalities

| AI Component | Purpose |
|---|---|
| Career Recommendation Engine | Analyses learner profiles and recommends suitable career paths |
| Skill Gap Analysis | Identifies existing and missing skills |
| Learning Roadmap Generator | Creates structured and personalised learning plans |
| Project Recommendation Engine | Generates practical project ideas aligned with career goals |

### AI Processing Workflow

1. The learner provides profile information through the onboarding process.
2. The Flask backend retrieves the relevant information from the database.
3. The AI service prepares a contextual prompt using the learner's information and relevant career data.
4. The Gemini API processes the request.
5. The generated response is returned to the backend.
6. The application presents the results through its user interface.
7. Generated learning roadmaps and progress information are stored in the database where applicable.

The application uses structured AI responses to present career recommendations, skill analysis, roadmaps, and project suggestions.

**AI Service:** Google Gemini API  
**Integration:** Python Google Gen AI SDK

---

## 7. Technology Stack

### Backend Development
- **Python:** Core programming language and application logic.
- **Flask:** Web application framework and backend routing.
- **Flask-SQLAlchemy:** Database integration and ORM.
- **SQLite:** Relational database for application data.

### Artificial Intelligence
- **Google Gemini API:** AI-powered career analysis, skill gap identification, learning roadmap generation, and project recommendations.
- **Google Gen AI SDK:** Python integration with Gemini.

### Frontend Development
- **HTML5:** Application structure.
- **CSS3:** Styling and responsive user interface.
- **JavaScript:** Client-side interactions and dynamic content updates.

### Development and Configuration
- **Visual Studio Code:** Development environment.
- **Python Virtual Environment:** Dependency isolation.
- **python-dotenv:** Environment variable management.
- **Git and GitHub:** Version control and source code hosting.

---

## 8. System Architecture

PathPilot AI follows a modular client-server architecture.

### Architecture Components

**1. Presentation Layer**

The frontend provides the user interface for registration, login, onboarding, career exploration, AI recommendations, project discovery, and progress tracking.

Technologies: HTML, CSS, JavaScript.

**2. Application Layer**

The Flask backend manages application routes, user sessions, profile processing, career-related requests, roadmap operations, and communication with the AI service.

Technology: Python and Flask.

**3. AI Service Layer**

The dedicated AI service communicates with Google's Gemini API to process contextual prompts and generate personalised career development outputs.

Technology: Google Gemini API and Google Gen AI SDK.

**4. Data Layer**

The database stores user accounts, student profiles, learning roadmaps, and roadmap tasks.

Technologies: SQLite and Flask-SQLAlchemy.

### High-Level Data Flow

```text
              LEARNER
                 |
                 v
          FRONTEND INTERFACE
          HTML | CSS | JavaScript
                 |
                 v
           FLASK BACKEND
          Application Routes
                 |
        +--------+---------+
        |                  |
        v                  v
   DATABASE             AI SERVICE
   SQLite          Google Gemini API
        |                  |
        |                  v
        |           AI-Generated Results
        |                  |
        +--------+---------+
                 |
                 v
          FRONTEND RESPONSE
                 |
                 v
        PERSONALIZED DASHBOARD
```

---

## 9. Database Design

PathPilot AI uses SQLite with Flask-SQLAlchemy to manage application data.

The current database models include:

### User
Manages account-related information and authentication details.

### StudentProfile
Stores learner information collected during onboarding, including academic background, experience, skills, interests, goals, and learning preferences.

### LearningRoadmap
Stores generated learning roadmaps associated with individual users and selected career paths.

### RoadmapTask
Stores individual learning tasks associated with a roadmap, including task descriptions and completion information.

The database relationships support personalised learning journeys and persistent progress tracking.

---

## 10. Installation and Setup

Follow these instructions to run PathPilot AI locally.

### Prerequisites

Ensure the following are installed:

- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python-compatible editor.
- A Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/bavatharini-ct/PathPilot-AI.git
```

Navigate into the project directory:

```bash
cd PathPilot-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

For macOS or Linux:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install Flask Flask-SQLAlchemy python-dotenv google-genai
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own API key.

Never commit or publish the `.env` file.

### Step 5: Initialise the Database

Run the database migration script:

```bash
python migrate_db.py
```

### Step 6: Start the Application

```bash
python run.py
```

Open the local application in your browser using the address displayed in the terminal.

---

## 11. Project Structure

```text
PathPilot-AI/
│
├── app/
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── profile.py
│   │   └── career.py
│   │
│   ├── templates/
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── onboarding.html
│   │   ├── careers.html
│   │   └── my_roadmaps.html
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   │
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   └── ai_service.py
│
├── config.py
├── migrate_db.py
├── run.py
├── .env.example
└── .gitignore
```

---

## 12. Security Considerations

Security and responsible handling of user information are important considerations in PathPilot AI.

The current implementation includes:

- Password hashing for user authentication.
- Environment variables for sensitive API configuration.
- `.gitignore` rules to exclude secret configuration files.
- Exclusion of local database files and virtual environments from version control.
- Backend-side authentication checks for protected learning journey operations.
- User ownership checks when accessing and updating saved roadmaps and tasks.

Users should maintain their own private API keys and avoid publishing credentials in source code or public repositories.

---

## 13. Future Enhancements

PathPilot AI is designed to evolve into a more comprehensive AI-powered career development ecosystem.

Potential future enhancements include:

- Interactive technical skill assessments and proficiency scoring.
- Skill assessment history and competency tracking.
- Adaptive roadmaps that evolve as learners acquire new skills.
- Integrated learning resources and course recommendations.
- AI-powered career mentoring and conversational assistance.
- Interview preparation and mock interview simulations.
- Resume analysis and improvement recommendations.
- Portfolio evaluation and project submission tracking.
- Industry skill-demand analysis and career trend insights.
- Enhanced analytics for learning consistency and long-term progress.

These enhancements aim to extend the platform beyond career discovery into continuous career development.

---

## 14. Demo

**Project Demonstration Video**

A complete demonstration of PathPilot AI, including user onboarding, AI-powered career recommendations, skill gap analysis, personalised learning roadmaps, project recommendations, and progress tracking.

**Demo Video:** https://drive.google.com/file/d/13bNEQHakBTi3j1V65WmphS7phFAbuk_9/view?usp=drive_link

---

## 15. Hackathon Information

**Project Name:** PathPilot AI

**Hackathon:** AI-Powered Career Development Hackathon

**Organiser:** UnsaidTalks Education

**Domain:** Artificial Intelligence

**Participation:** Individual

**Repository:** https://github.com/bavatharini-ct/PathPilot-AI

---

## Conclusion

PathPilot AI aims to make career development more accessible and actionable by connecting artificial intelligence with personalised learning and practical skill development.

By bringing career exploration, skill gap analysis, structured learning roadmaps, project recommendations, and progress tracking together, the platform helps learners move from uncertainty towards a more informed and organised career journey.

**PathPilot AI — Discover your direction. Build your skills. Navigate your future.**
