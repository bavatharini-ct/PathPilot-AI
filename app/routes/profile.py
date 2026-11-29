
from datetime import datetime

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from app.database import db
from app.models import User, StudentProfile

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/onboarding", methods=["GET", "POST"])
def onboarding():

    user_id = session.get("user_id")

    if not user_id:
        flash("Please sign in to continue.", "error")
        return redirect(url_for("auth.login"))

    user = db.session.get(User, user_id)

    if user is None:
        session.clear()
        flash("Please sign in again.", "error")
        return redirect(url_for("auth.login"))

    profile = StudentProfile.query.filter_by(
        user_id=user.id
    ).first()

    if request.method == "POST":

        form_data = request.form

        education_level = form_data.get("education_level", "").strip()
        study_status = form_data.get("study_status", "").strip()
        degree = form_data.get("degree", "").strip()
        institution = form_data.get("institution", "").strip()

        study_start_year = form_data.get("study_start_year", "").strip()
        graduation_year = form_data.get("graduation_year", "").strip()

        skills = form_data.get("skills", "").strip()
        interests = form_data.getlist("interests")

        career_goal = form_data.get("career_goal", "").strip()
        career_motivation = form_data.get("career_motivation", "").strip()

        experience_level = form_data.get("experience_level", "").strip()
        experience_type = form_data.get("experience_type", "").strip()
        experience_details = form_data.get("experience_details", "").strip()

        weekly_hours = form_data.get("weekly_learning_hours", "").strip()
        learning_preference = form_data.get("learning_preference", "").strip()

        current_year = datetime.now().year

        def valid_year(value, minimum=1950, maximum=None):
            if not value:
                return False

            try:
                year = int(value)
                upper_limit = maximum or current_year + 10
                return minimum <= year <= upper_limit
            except ValueError:
                return False

        # Validate common profile information
        if not all([
            education_level,
            study_status,
            degree,
            institution,
            skills,
            interests,
            career_goal,
            experience_level,
            experience_type,
            weekly_hours,
            learning_preference
        ]):
            flash("Please complete all required profile sections.", "error")
            return render_template(
                "onboarding.html",
                profile=profile,
                form_data=form_data
            )

        # Validate academic timeline
        if study_status == "Currently studying":

            if not valid_year(study_start_year):
                flash("Please enter a valid study start year.", "error")
                return render_template(
                    "onboarding.html",
                    profile=profile,
                    form_data=form_data
                )

            if not valid_year(graduation_year):
                flash("Please enter a valid expected graduation year.", "error")
                return render_template(
                    "onboarding.html",
                    profile=profile,
                    form_data=form_data
                )

            if int(graduation_year) < int(study_start_year):
                flash("Graduation year cannot be earlier than the start year.", "error")
                return render_template(
                    "onboarding.html",
                    profile=profile,
                    form_data=form_data
                )

        elif study_status == "Graduated":

            if not valid_year(graduation_year):
                flash("Please enter a valid graduation year.", "error")
                return render_template(
                    "onboarding.html",
                    profile=profile,
                    form_data=form_data
                )

        elif study_status == "Discontinued":

            if not valid_year(study_start_year):
                flash("Please enter a valid study start year.", "error")
                return render_template(
                    "onboarding.html",
                    profile=profile,
                    form_data=form_data
                )

        else:
            flash("Please select a valid study status.", "error")
            return render_template(
                "onboarding.html",
                profile=profile,
                form_data=form_data
            )

        # Validate experience type
        allowed_experience_types = [
            "Fresher",
            "Internship",
            "Employed",
            "Freelance"
        ]

        if experience_type not in allowed_experience_types:
            flash("Please select a valid experience type.", "error")
            return render_template(
                "onboarding.html",
                profile=profile,
                form_data=form_data
            )

        if experience_type != "Fresher" and not experience_details:
            flash("Please provide details about your experience.", "error")
            return render_template(
                "onboarding.html",
                profile=profile,
                form_data=form_data
            )

        # Validate weekly learning hours
        try:
            weekly_hours = int(weekly_hours)

            if weekly_hours not in [3, 5, 10, 15, 20, 25]:
                raise ValueError

        except ValueError:
            flash("Please select valid weekly learning hours.", "error")
            return render_template(
                "onboarding.html",
                profile=profile,
                form_data=form_data
            )

        # Create or update student profile
        if profile is None:
            profile = StudentProfile(user_id=user.id)
            db.session.add(profile)

        profile.education_level = education_level
        profile.study_status = study_status
        profile.degree = degree
        profile.institution = institution

        profile.study_start_year = (
            int(study_start_year) if study_start_year else None
        )

        profile.graduation_year = (
            int(graduation_year) if graduation_year else None
        )

        profile.skills = skills
        profile.interests = ", ".join(interests)
        profile.career_goal = career_goal
        profile.career_motivation = career_motivation

        profile.experience_level = experience_level
        profile.experience_type = experience_type

        profile.experience_details = (
            experience_details if experience_type != "Fresher" else ""
        )

        profile.weekly_learning_hours = weekly_hours
        profile.learning_preference = learning_preference

        db.session.commit()

        flash(
            "Your student profile has been saved successfully!",
            "success"
        )

        return redirect(url_for("career.explore"))

    return render_template(
        "onboarding.html",
        profile=profile,
        form_data={}
    )
