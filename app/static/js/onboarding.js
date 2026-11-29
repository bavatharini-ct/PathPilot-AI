
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("onboardingForm");
    if (!form) return;

    const steps = [...document.querySelectorAll(".form-step")];
    const nextButton = document.getElementById("nextButton");
    const backButton = document.getElementById("backButton");
    const submitButton = document.getElementById("submitButton");
    const progressFill = document.getElementById("progressFill");
    const stepLabel = document.getElementById("stepLabel");
    const progressPercent = document.getElementById("progressPercent");
    const stepNames = [...document.querySelectorAll(".step-names span")];

    let currentStep = 0;

    const studyStatus = document.getElementById("study_status");
    const startYearGroup = document.getElementById("startYearGroup");
    const graduationYearGroup = document.getElementById("graduationYearGroup");
    const startYear = document.getElementById("study_start_year");
    const graduationYear = document.getElementById("graduation_year");
    const graduationLabel = document.getElementById("graduationLabel");

    const experienceType = document.getElementById("experience_type");
    const experienceDetailsGroup = document.getElementById("experienceDetailsGroup");
    const experienceDetails = document.getElementById("experience_details");

    function updateAcademicFields() {
        const status = studyStatus.value;

        startYearGroup.classList.toggle(
            "visible",
            status === "Currently studying" || status === "Discontinued"
        );

        graduationYearGroup.classList.toggle(
            "visible",
            status === "Currently studying" || status === "Graduated"
        );

        startYear.required = status === "Currently studying" || status === "Discontinued";
        graduationYear.required = status === "Currently studying" || status === "Graduated";

        graduationLabel.textContent =
            status === "Graduated"
                ? "Graduation year *"
                : "Expected graduation year *";
    }

    function updateExperienceFields() {
        const hasExperience = experienceType.value !== "" &&
            experienceType.value !== "Fresher";

        experienceDetailsGroup.classList.toggle("visible", hasExperience);
        experienceDetails.required = hasExperience;

        if (!hasExperience) {
            experienceDetails.value = "";
        }
    }

    function updateProgress() {
        const number = currentStep + 1;
        const percentage = number * 25;

        progressFill.style.width = `${percentage}%`;
        stepLabel.textContent = `STEP 0${number} OF 04`;
        progressPercent.textContent = `${percentage}% COMPLETE`;

        stepNames.forEach((name, index) => {
            name.classList.toggle("active", index <= currentStep);
        });

        steps.forEach((step, index) => {
            step.classList.toggle("active", index === currentStep);
        });

        backButton.hidden = currentStep === 0;
        nextButton.hidden = currentStep === steps.length - 1;
        submitButton.hidden = currentStep !== steps.length - 1;
    }

    function validateCurrentStep() {
        const currentFields = [
            ...steps[currentStep].querySelectorAll("input, select, textarea")
        ];

        for (const field of currentFields) {
            if (field.type === "checkbox") continue;

            if (!field.checkValidity()) {
                field.reportValidity();
                field.focus();
                return false;
            }
        }

        if (currentStep === 2) {
            const selectedInterests = form.querySelectorAll(
                'input[name="interests"]:checked'
            );

            if (selectedInterests.length === 0) {
                alert("Please select at least one interest to continue.");
                return false;
            }
        }

        if (currentStep === 0) {
            const status = studyStatus.value;
            const start = Number(startYear.value);
            const graduation = Number(graduationYear.value);

            if (
                status === "Currently studying" &&
                graduation < start
            ) {
                graduationYear.setCustomValidity(
                    "Graduation year cannot be earlier than study start year."
                );
                graduationYear.reportValidity();
                graduationYear.focus();
                graduationYear.setCustomValidity("");
                return false;
            }
        }

        return true;
    }

    nextButton.addEventListener("click", () => {
        if (!validateCurrentStep()) return;

        if (currentStep < steps.length - 1) {
            currentStep++;
            updateProgress();
            window.scrollTo({ top: 0, behavior: "smooth" });
        }
    });

    backButton.addEventListener("click", () => {
        if (currentStep > 0) {
            currentStep--;
            updateProgress();
            window.scrollTo({ top: 0, behavior: "smooth" });
        }
    });

    form.addEventListener("submit", (event) => {
        if (currentStep !== steps.length - 1 || !validateCurrentStep()) {
            event.preventDefault();
            return;
        }

        submitButton.disabled = true;
        submitButton.textContent = "Saving your profile...";
    });

    form.querySelectorAll(".interest-option input").forEach((checkbox) => {
        const updateSelection = () => {
            checkbox.closest(".interest-option").classList.toggle(
                "selected",
                checkbox.checked
            );
        };

        checkbox.addEventListener("change", updateSelection);
        updateSelection();
    });

    studyStatus.addEventListener("change", updateAcademicFields);
    experienceType.addEventListener("change", updateExperienceFields);

    updateAcademicFields();
    updateExperienceFields();
    updateProgress();
});
