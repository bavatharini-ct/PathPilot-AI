
from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, session, flash

from app.models import User, StudentProfile, LearningRoadmap, RoadmapTask

from app.database import db
import json
from flask import jsonify, request
from app.ai_service import generate_ai_response

career_bp = Blueprint("career", __name__)



CAREERS = [
    {
        "id": "ai-engineer",
        "title": "AI Engineer",
        "category": "Artificial Intelligence",
        "description": "Build intelligent applications and AI-powered systems.",
        "skills": [
            "Python", "Machine Learning", "Deep Learning",
            "Neural Networks", "Natural Language Processing",
            "Generative AI", "APIs", "Model Deployment",
            "Data Processing", "Prompt Engineering"
        ],
        "level": "Intermediate"
    },
    {
        "id": "ml-engineer",
        "title": "Machine Learning Engineer",
        "category": "Artificial Intelligence",
        "description": "Develop, train and deploy machine learning models.",
        "skills": [
            "Python", "Statistics", "Linear Algebra",
            "Scikit-learn", "TensorFlow", "PyTorch",
            "Feature Engineering", "Model Evaluation",
            "MLOps", "Model Deployment"
        ],
        "level": "Intermediate"
    },
    {
        "id": "data-scientist",
        "title": "Data Scientist",
        "category": "Data and Analytics",
        "description": "Extract insights and build predictive solutions from data.",
        "skills": [
            "Python", "Statistics", "Probability",
            "SQL", "Data Analysis", "Data Visualisation",
            "Machine Learning", "Pandas", "NumPy",
            "Data Storytelling"
        ],
        "level": "Intermediate"
    },
    {
        "id": "data-analyst",
        "title": "Data Analyst",
        "category": "Data and Analytics",
        "description": "Analyse information and communicate data-driven findings.",
        "skills": [
            "SQL", "Microsoft Excel", "Python",
            "Data Cleaning", "Data Visualisation",
            "Power BI", "Tableau", "Statistics",
            "Dashboard Development", "Business Analysis"
        ],
        "level": "Beginner"
    },
    {
        "id": "software-developer",
        "title": "Software Developer",
        "category": "Software Development",
        "description": "Design and build software applications and systems.",
        "skills": [
            "Programming", "Python", "Java",
            "Data Structures", "Algorithms",
            "Object-Oriented Programming", "SQL",
            "Git and GitHub", "Debugging",
            "Software Testing"
        ],
        "level": "Beginner"
    },
    {
        "id": "web-developer",
        "title": "Web Developer",
        "category": "Software Development",
        "description": "Create interactive websites and web applications.",
        "skills": [
            "HTML", "CSS", "JavaScript",
            "Responsive Web Design", "React",
            "Python", "Flask", "REST APIs",
            "SQL", "Git and GitHub"
        ],
        "level": "Beginner"
    },
    {
        "id": "app-developer",
        "title": "Mobile App Developer",
        "category": "Software Development",
        "description": "Build applications for mobile devices.",
        "skills": [
            "Java", "Kotlin", "Flutter",
            "Dart", "Android Development",
            "Mobile UI Design", "REST APIs",
            "Firebase", "SQLite",
            "Mobile App Testing"
        ],
        "level": "Beginner"
    },
    {
        "id": "cybersecurity",
        "title": "Cybersecurity Analyst",
        "category": "Cybersecurity",
        "description": "Protect systems, networks and information from cyber threats.",
        "skills": [
            "Computer Networking", "Linux",
            "Security Fundamentals", "Python",
            "Network Security", "Cryptography",
            "Threat Analysis", "Vulnerability Assessment",
            "SIEM Tools", "Incident Response"
        ],
        "level": "Beginner"
    },
    {
        "id": "cloud-engineer",
        "title": "Cloud Engineer",
        "category": "Cloud Computing",
        "description": "Build and manage scalable cloud infrastructure.",
        "skills": [
            "Linux", "Computer Networking", "AWS",
            "Microsoft Azure", "Cloud Architecture",
            "Docker", "Kubernetes", "Python",
            "Infrastructure as Code", "CI/CD"
        ],
        "level": "Intermediate"
    },
    {
        "id": "ui-ux-designer",
        "title": "UI/UX Designer",
        "category": "Design and Technology",
        "description": "Design accessible and intuitive digital experiences.",
        "skills": [
            "Design Thinking", "User Research",
            "Wireframing", "Prototyping", "Figma",
            "User Interface Design", "User Experience Design",
            "Usability Testing", "Information Architecture",
            "Accessibility"
        ],
        "level": "Beginner"
    },
    {
        "id": "bioinformatics",
        "title": "Bioinformatics Specialist",
        "category": "Science and Technology",
        "description": "Apply computing and data analysis to biological research.",
        "skills": [
            "Python", "Statistics", "Molecular Biology",
            "Genetics", "Biological Data Analysis",
            "Sequence Analysis", "Bioinformatics Tools",
            "R Programming", "Data Visualisation",
            "Computational Biology"
        ],
        "level": "Intermediate"
    },
    {
        "id": "fintech-analyst",
        "title": "FinTech Analyst",
        "category": "Finance and Technology",
        "description": "Use technology and data to solve financial problems.",
        "skills": [
            "Financial Concepts", "SQL", "Data Analysis",
            "Python", "Financial Modelling",
            "Statistics", "Risk Analysis",
            "Excel", "Financial Technology",
            "Data Visualisation"
        ],
        "level": "Beginner"
    }
]


@career_bp.route("/explore")
def explore():

    user_id = session.get("user_id")

    if not user_id:
        flash("Please sign in to explore careers.", "error")
        return redirect(url_for("auth.login"))

    user = db_user = User.query.get(user_id)

    if user is None:
        session.clear()
        return redirect(url_for("auth.login"))

    profile = StudentProfile.query.filter_by(user_id=user.id).first()

    if profile is None:
        flash("Please complete your student profile first.", "error")
        return redirect(url_for("profile.onboarding"))

    return render_template(
        "careers.html",
        user=user,
        profile=profile,
        careers=CAREERS
    )

@career_bp.route("/recommend", methods=["POST"])
def recommend():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    user = User.query.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    profile = StudentProfile.query.filter_by(user_id=user.id).first()

    if profile is None:
        return jsonify({"error": "Complete your profile first."}), 400

    career_options = [
        {
            "id": career["id"],
            "title": career["title"],
            "category": career["category"],
            "skills": career["skills"]
        }
        for career in CAREERS
    ]

    student_data = {
        "education": profile.education_level,
        "degree": profile.degree,
        "study_status": profile.study_status,
        "skills": profile.skills,
        "interests": profile.interests,
        "career_goal": profile.career_goal,
        "motivation": profile.career_motivation,
        "experience_level": profile.experience_level,
        "experience_type": profile.experience_type,
        "weekly_learning_hours": profile.weekly_learning_hours,
        "learning_preference": profile.learning_preference
    }

    prompt = f"""
You are PathPilot AI, a professional technology career advisor.

Analyse this student's profile and recommend the three most suitable
career paths from the supplied career catalogue.

STUDENT PROFILE:
{json.dumps(student_data, ensure_ascii=False)}

AVAILABLE CAREERS:
{json.dumps(career_options, ensure_ascii=False)}

Consider the student's education, skills, interests, experience,
career goal and available learning time.

Return ONLY valid JSON in this exact structure:

{{
    "summary": "A personalised explanation of the student's career direction.",
    "recommendations": [
        {{
            "career_id": "exact career id from the catalogue",
            "match_reason": "Why this career suits the student.",
            "existing_skills": ["skills the student already has"],
            "missing_skills": ["skills the student should develop"],
            "next_step": "One practical action the student can take."
        }}
    ]
}}

Rules:
- Recommend exactly three careers from the catalogue.
- Use only career IDs supplied in the catalogue.
- Do not invent skills the student already possesses.
- Select existing_skills and missing_skills only from the relevant career's supplied skill catalogue.
- Do not recommend skills outside that career's catalogue.
- Be realistic and encouraging.
- Keep explanations specific to the student's profile.
- Return JSON only, without Markdown fences.
"""

    try:
        ai_text = generate_ai_response(prompt)

        # Remove Markdown code fences if the model includes them
        ai_text = ai_text.strip()

        if ai_text.startswith("```"):
            ai_text = ai_text.split("\n", 1)[1]
            ai_text = ai_text.rsplit("```", 1)[0].strip()

        result = json.loads(ai_text)

        valid_ids = {career["id"] for career in CAREERS}

        recommendations = result.get("recommendations", [])

        if not isinstance(recommendations, list):
            raise ValueError("Invalid recommendations format.")

        recommendations = [
            item for item in recommendations
            if isinstance(item, dict)
            and item.get("career_id") in valid_ids
        ][:3]

        if not recommendations:
            raise ValueError("No valid career recommendations returned.")

        return jsonify({
            "success": True,
            "summary": result.get("summary", ""),
            "recommendations": recommendations
        })

    except Exception as error:
        print(f"Career recommendation error: {error}")

        return jsonify({
            "error": "We couldn't generate recommendations right now. Please try again."
        }), 503


@career_bp.route("/roadmap", methods=["POST"])
def generate_roadmap():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    user = User.query.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    profile = StudentProfile.query.filter_by(user_id=user.id).first()

    if profile is None:
        return jsonify({"error": "Complete your profile first."}), 400

    data = request.get_json(silent=True) or {}
    career_id = data.get("career_id", "")

    if not isinstance(career_id, str):
        return jsonify({"error": "Invalid career selection."}), 400

    career_id = career_id.strip()

    selected_career = next(
        (career for career in CAREERS if career["id"] == career_id),
        None
    )

    if selected_career is None:
        return jsonify({"error": "Please select a valid career."}), 400

    student_data = {
        "education": profile.education_level,
        "degree": profile.degree,
        "skills": profile.skills,
        "experience_level": profile.experience_level,
        "interests": profile.interests,
        "weekly_learning_hours": profile.weekly_learning_hours,
        "learning_preference": profile.learning_preference
    }

    prompt = f"""
You are PathPilot AI, an expert technology learning mentor.

Create a practical personalised 12-week learning roadmap for this student.

TARGET CAREER:
{json.dumps(selected_career)}

STUDENT PROFILE:
{json.dumps(student_data)}

Return ONLY valid JSON in this structure:

{{
    "career": "{selected_career['title']}",
    "overview": "A short personalised roadmap introduction.",
    "duration": "12 weeks",
    "weekly_hours": "Based on the student's availability",
    "phases": [
        {{
            "phase": "Phase 1",
            "title": "Learning phase title",
            "weeks": "Weeks 1-3",
            "goal": "What the student will achieve",
            "skills": ["Skill 1", "Skill 2"],
            "tasks": [
                "Specific practical learning task",
                "Another practical task"
            ],
            "project": "A small practical project"
        }}
    ]
}}

Rules:
- Create exactly four progressive phases.
- Cover all 12 weeks.
- Adapt the roadmap to the student's existing skills.
- Respect the student's available weekly learning hours.
- Include practical projects.
- Make tasks achievable and specific.
- Do not assume the student already knows missing skills.
- Return JSON only, without Markdown fences.
"""

    try:
        ai_text = generate_ai_response(prompt).strip()

        if ai_text.startswith("```"):
            ai_text = ai_text.split("\n", 1)[1]
            ai_text = ai_text.rsplit("```", 1)[0].strip()

        result = json.loads(ai_text)

        phases = result.get("phases")

        if not isinstance(phases, list) or len(phases) != 4:
            raise ValueError("Invalid roadmap phases.")

        # Validate and save the roadmap
        roadmap = LearningRoadmap(
            user_id=user.id,
            career_id=selected_career["id"],
            career_title=selected_career["title"],
            overview=result.get("overview", ""),
            duration=result.get("duration", "12 weeks"),
            weekly_hours=str(result.get("weekly_hours", ""))
        )

        db.session.add(roadmap)
        db.session.flush()

        for index, phase in enumerate(phases, start=1):

            if not isinstance(phase, dict):
                raise ValueError("Invalid roadmap phase.")

            phase_title = phase.get("title")
            weeks = phase.get("weeks")
            goal = phase.get("goal")
            tasks = phase.get("tasks")
            skills = phase.get("skills", [])

            if not all(
                isinstance(value, str) and value.strip()
                for value in [phase_title, weeks, goal]
            ):
                raise ValueError("Incomplete roadmap phase.")

            if not isinstance(tasks, list) or not tasks:
                raise ValueError("Each phase must contain learning tasks.")

            if not isinstance(skills, list):
                raise ValueError("Invalid phase skills.")

            for task_index, task in enumerate(tasks, start=1):

                if not isinstance(task, str) or not task.strip():
                    raise ValueError("Invalid learning task.")

                task_record = RoadmapTask(
                    roadmap_id=roadmap.id,
                    phase_number=index,
                    phase_title=phase_title,
                    weeks=weeks,
                    learning_goal=goal,
                    task_title=f"Task {task_index}",
                    task_description=task,
                    project=phase.get("project", ""),
                    is_completed=False
                )

                db.session.add(task_record)

        db.session.commit()

        return jsonify({
            "success": True,
            "roadmap_id": roadmap.id,
            "roadmap": result
        })

    except Exception as error:

        db.session.rollback()

        print(f"Roadmap generation error: {error}")

        return jsonify({
            "error": "Unable to generate and save your roadmap right now. Please try again."
        }), 503


    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    user = User.query.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    profile = StudentProfile.query.filter_by(user_id=user.id).first()

    if profile is None:
        return jsonify({"error": "Complete your profile first."}), 400

    data = request.get_json(silent=True) or {}
    career_id = data.get("career_id", "").strip()

    selected_career = next(
        (career for career in CAREERS if career["id"] == career_id),
        None
    )

    if selected_career is None:
        return jsonify({"error": "Please select a valid career."}), 400

    student_data = {
        "education": profile.education_level,
        "degree": profile.degree,
        "skills": profile.skills,
        "experience_level": profile.experience_level,
        "interests": profile.interests,
        "weekly_learning_hours": profile.weekly_learning_hours,
        "learning_preference": profile.learning_preference
    }

    prompt = f"""
You are PathPilot AI, an expert technology learning mentor.

Create a practical personalised 12-week learning roadmap for this student.

TARGET CAREER:
{json.dumps(selected_career)}

STUDENT PROFILE:
{json.dumps(student_data)}

Return ONLY valid JSON in this structure:

{{
    "career": "{selected_career['title']}",
    "overview": "A short personalised roadmap introduction.",
    "duration": "12 weeks",
    "weekly_hours": "Based on the student's availability",
    "phases": [
        {{
            "phase": "Phase 1",
            "title": "Learning phase title",
            "weeks": "Weeks 1-3",
            "goal": "What the student will achieve",
            "skills": ["Skill 1", "Skill 2"],
            "tasks": [
                "Specific practical learning task",
                "Another practical task"
            ],
            "project": "A small practical project"
        }}
    ]
}}

Rules:
- Create exactly four progressive phases.
- Cover all 12 weeks.
- Adapt the roadmap to the student's existing skills.
- Respect the student's available weekly learning hours.
- Include practical projects.
- Make tasks achievable and specific.
- Do not assume the student already knows missing skills.
- Return JSON only, without Markdown fences.
"""

    try:
        ai_text = generate_ai_response(prompt).strip()

        if ai_text.startswith("```"):
            ai_text = ai_text.split("\n", 1)[1]
            ai_text = ai_text.rsplit("```", 1)[0].strip()

        result = json.loads(ai_text)

        phases = result.get("phases", [])

        if not isinstance(phases, list) or len(phases) != 4:
            raise ValueError("Invalid roadmap phases.")

        for phase in phases:
            if not isinstance(phase, dict):
                raise ValueError("Invalid roadmap phase.")

            if not all(
                isinstance(phase.get(field), str)
                for field in ["title", "weeks", "goal"]
            ):
                raise ValueError("Incomplete roadmap phase.")

        return jsonify({
            "success": True,
            "roadmap": result
        })

    except Exception as error:
        print(f"Roadmap generation error: {error}")

        return jsonify({
            "error": "Unable to generate your roadmap right now. Please try again."
        }), 503

# Retrieve the logged-in student's saved roadmaps
@career_bp.route("/my-roadmaps", methods=["GET"])
def my_roadmaps():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    roadmaps = (
        LearningRoadmap.query
        .filter_by(user_id=user_id)
        .order_by(LearningRoadmap.created_at.desc())
        .all()
    )

    results = []

    for roadmap in roadmaps:

        total_tasks = len(roadmap.tasks)

        completed_tasks = sum(
            1 for task in roadmap.tasks if task.is_completed
        )

        progress = (
            round((completed_tasks / total_tasks) * 100)
            if total_tasks else 0
        )

        results.append({
            "id": roadmap.id,
            "career_id": roadmap.career_id,
            "career_title": roadmap.career_title,
            "overview": roadmap.overview,
            "duration": roadmap.duration,
            "created_at": roadmap.created_at.isoformat()
                if roadmap.created_at else None,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "progress": progress
        })

    return jsonify({
        "success": True,
        "roadmaps": results
    })


# Retrieve the tasks belonging to one saved roadmap
@career_bp.route("/my-roadmaps/<int:roadmap_id>", methods=["GET"])
def roadmap_details(roadmap_id):

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    roadmap = LearningRoadmap.query.filter_by(
        id=roadmap_id,
        user_id=user_id
    ).first()

    if roadmap is None:
        return jsonify({"error": "Roadmap not found."}), 404

    tasks = []

    for task in roadmap.tasks:
        tasks.append({
            "id": task.id,
            "phase_number": task.phase_number,
            "phase_title": task.phase_title,
            "weeks": task.weeks,
            "learning_goal": task.learning_goal,
            "task_title": task.task_title,
            "task_description": task.task_description,
            "project": task.project,
            "is_completed": task.is_completed,
            "completed_at": task.completed_at.isoformat()
                if task.completed_at else None
        })

    return jsonify({
        "success": True,
        "roadmap": {
            "id": roadmap.id,
            "career_title": roadmap.career_title,
            "overview": roadmap.overview,
            "duration": roadmap.duration,
            "weekly_hours": roadmap.weekly_hours,
            "tasks": tasks
        }
    })


# Update an individual learning task
@career_bp.route("/roadmap/task/<int:task_id>", methods=["PATCH"])
def update_roadmap_task(task_id):

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    task = (
        RoadmapTask.query
        .join(LearningRoadmap)
        .filter(
            RoadmapTask.id == task_id,
            LearningRoadmap.user_id == user_id
        )
        .first()
    )

    if task is None:
        return jsonify({"error": "Learning task not found."}), 404

    data = request.get_json(silent=True) or {}
    completed = data.get("is_completed")

    if not isinstance(completed, bool):
        return jsonify({
            "error": "A valid completion status is required."
        }), 400

    task.is_completed = completed
    task.completed_at = datetime.utcnow() if completed else None

    try:
        db.session.commit()

        return jsonify({
            "success": True,
            "task_id": task.id,
            "is_completed": task.is_completed,
            "completed_at": task.completed_at.isoformat()
                if task.completed_at else None
        })

    except Exception as error:
        db.session.rollback()
        print(f"Task update error: {error}")

        return jsonify({
            "error": "Unable to update your progress."
        }), 500

@career_bp.route("/journeys")
def journeys():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    return render_template("my_roadmaps.html")


@career_bp.route("/projects", methods=["POST"])
def recommend_projects():

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"error": "Please sign in first."}), 401

    user = User.query.get(user_id)

    if user is None:
        return jsonify({"error": "User not found."}), 404

    profile = StudentProfile.query.filter_by(user_id=user.id).first()

    if profile is None:
        return jsonify({"error": "Complete your profile first."}), 400

    data = request.get_json(silent=True) or {}
    career_id = data.get("career_id", "")

    if not isinstance(career_id, str):
        return jsonify({"error": "Invalid career selection."}), 400

    career_id = career_id.strip()

    selected_career = next(
        (career for career in CAREERS if career["id"] == career_id),
        None
    )

    if selected_career is None:
        return jsonify({"error": "Please select a valid career."}), 400

    student_data = {
        "education": profile.education_level,
        "degree": profile.degree,
        "skills": profile.skills,
        "experience_level": profile.experience_level,
        "experience_type": profile.experience_type,
        "interests": profile.interests,
        "career_goal": profile.career_goal,
        "weekly_learning_hours": profile.weekly_learning_hours,
        "learning_preference": profile.learning_preference
    }

    prompt = f"""
You are PathPilot AI, an experienced technology project mentor.

Recommend exactly four practical portfolio projects for this student.

TARGET CAREER:
{json.dumps(selected_career, ensure_ascii=False)}

STUDENT PROFILE:
{json.dumps(student_data, ensure_ascii=False)}

The projects must progress from beginner to more challenging levels.
Adapt the project ideas to the student's current experience and skills.
Avoid projects that are unrealistic for the student's background.

Return ONLY valid JSON in this exact structure:

{{
    "introduction": "A personalised explanation of why these projects will help.",
    "projects": [
        {{
            "title": "Project title",
            "difficulty": "Beginner",
            "description": "What the project does and the problem it solves.",
            "skills": ["Skill 1", "Skill 2"],
            "tools": ["Tool 1", "Tool 2"],
            "deliverables": ["Expected outcome 1", "Expected outcome 2"]
        }}
    ]
}}

Rules:
- Return exactly four projects.
- Use progressive difficulty: Beginner, Intermediate, Intermediate, Advanced.
- Make projects practical and portfolio-worthy.
- Clearly explain the purpose of every project.
- Recommend realistic tools and technologies.
- Do not claim the student already knows skills that are not in their profile.
- Return JSON only, without Markdown fences.
"""

    try:
        ai_text = generate_ai_response(prompt).strip()

        if ai_text.startswith("```"):
            ai_text = ai_text.split("\n", 1)[1]
            ai_text = ai_text.rsplit("```", 1)[0].strip()

        result = json.loads(ai_text)

        projects = result.get("projects")

        if not isinstance(projects, list) or len(projects) != 4:
            raise ValueError("Invalid project recommendations.")

        for project in projects:
            if not isinstance(project, dict):
                raise ValueError("Invalid project format.")

            required_fields = [
                "title", "difficulty", "description"
            ]

            if not all(
                isinstance(project.get(field), str)
                and project[field].strip()
                for field in required_fields
            ):
                raise ValueError("Incomplete project details.")

            for field in ["skills", "tools", "deliverables"]:
                if not isinstance(project.get(field), list):
                    raise ValueError("Invalid project information.")

        return jsonify({
            "success": True,
            "introduction": result.get("introduction", ""),
            "projects": projects
        })

    except Exception as error:
        print(f"Project recommendation error: {error}")

        return jsonify({
            "error": "Unable to generate project recommendations right now. Please try again."
        }), 503
