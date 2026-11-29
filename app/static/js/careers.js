
function showCareer(title) {
    alert("You selected: " + title + "\nDetailed career exploration is coming soon!");
}

const analyseButton = document.getElementById("analyseCareerBtn");
const loadingSection = document.getElementById("aiLoading");
const errorSection = document.getElementById("aiError");
const resultsSection = document.getElementById("aiResults");
const summaryElement = document.getElementById("aiSummary");
const recommendationCards = document.getElementById("recommendationCards");

// Skill gap elements
const skillGapSection = document.getElementById("skillGapSection");
const skillGapTitle = document.getElementById("skillGapTitle");
const skillGapDescription = document.getElementById("skillGapDescription");
const existingSkillList = document.getElementById("existingSkillList");
const missingSkillList = document.getElementById("missingSkillList");
const skillNextStep = document.getElementById("skillNextStep");

function createSkillTags(container, skills, emptyMessage) {
    container.replaceChildren();

    if (!Array.isArray(skills) || skills.length === 0) {
        const message = document.createElement("p");
        message.textContent = emptyMessage;
        container.appendChild(message);
        return;
    }

    skills.forEach(skill => {
        const tag = document.createElement("span");
        tag.className = "skill-tag";
        tag.textContent = skill;
        container.appendChild(tag);
    });
}

analyseButton.addEventListener("click", async function () {

    analyseButton.disabled = true;
    analyseButton.textContent = "Analysing your career fit...";

    loadingSection.hidden = false;
    errorSection.hidden = true;
    resultsSection.hidden = true;
    skillGapSection.hidden = true;

    try {

        const response = await fetch("/career/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            }
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to generate recommendations.");
        }

        if (!Array.isArray(data.recommendations) ||
            data.recommendations.length === 0) {
            throw new Error("No career recommendations were returned.");
        }

        summaryElement.textContent = data.summary || "";
        recommendationCards.replaceChildren();

        data.recommendations.forEach((item, index) => {

            const card = document.createElement("article");
            card.className = "recommendation-card";

            const title = document.createElement("h3");
            title.textContent = item.career_id
                .split("-")
                .map(word => word.charAt(0).toUpperCase() + word.slice(1))
                .join(" ");

            const reason = document.createElement("p");
            reason.textContent = item.match_reason || "";

            const existingHeading = document.createElement("h4");
            existingHeading.textContent = "Your existing skills";

            const existingSkills = document.createElement("p");
            existingSkills.textContent =
                Array.isArray(item.existing_skills) && item.existing_skills.length
                    ? item.existing_skills.join(" · ")
                    : "Keep building your foundation.";

            const missingHeading = document.createElement("h4");
            missingHeading.textContent = "Skills to develop";

            const missingSkills = document.createElement("p");
            missingSkills.textContent =
                Array.isArray(item.missing_skills) && item.missing_skills.length
                    ? item.missing_skills.join(" · ")
                    : "Continue strengthening your current skills.";

            const nextStepHeading = document.createElement("h4");
            nextStepHeading.textContent = "Your next step";

            const nextStep = document.createElement("p");
            nextStep.textContent = item.next_step || "";

            const skillButton = document.createElement("button");
            skillButton.type = "button";
            skillButton.className = "skill-analysis-button";
            skillButton.textContent = "View Skill Gap Analysis";

            skillButton.addEventListener("click", () => {
                displaySkillGap(item, title.textContent);
            });

            const roadmapButton = document.createElement("button");
            roadmapButton.type = "button";
            roadmapButton.className = "roadmap-button";
            roadmapButton.textContent = "Build My Roadmap →";

            roadmapButton.addEventListener("click", () => {
                generateRoadmap(item.career_id, roadmapButton);
            });

            const projectButton = document.createElement("button");
projectButton.type = "button";
projectButton.className = "project-button";
projectButton.textContent = "Find Projects →";

projectButton.addEventListener("click", () => {
    generateProjects(item.career_id, projectButton);
});

            card.append(
                title,
                reason,
                existingHeading,
                existingSkills,
                missingHeading,
                missingSkills,
                nextStepHeading,
                nextStep,
                skillButton,
                roadmapButton,
                projectButton
            );

            recommendationCards.appendChild(card);
        });

        resultsSection.hidden = false;

        resultsSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (error) {

        errorSection.textContent = error.message;
        errorSection.hidden = false;

    } finally {

        loadingSection.hidden = true;
        analyseButton.disabled = false;
        analyseButton.textContent = "✦ Analyse My Career Fit →";

    }
});

function displaySkillGap(item, careerTitle) {

    skillGapTitle.textContent = careerTitle + " — Skill Gap Analysis";

    skillGapDescription.textContent =
        "Here is how your current skills compare with the skills you need for this career.";

    createSkillTags(
        existingSkillList,
        item.existing_skills,
        "No existing skills identified yet. Start building your foundation!"
    );

    createSkillTags(
        missingSkillList,
        item.missing_skills,
        "No major skill gaps identified in this analysis."
    );

    skillNextStep.textContent =
        item.next_step || "Continue developing your skills through practical learning.";

    skillGapSection.hidden = false;

    skillGapSection.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });
}

async function generateRoadmap(careerId, button) {

    const loading = document.getElementById("roadmapLoading");
    const error = document.getElementById("roadmapError");
    const results = document.getElementById("roadmapResults");
    const phasesContainer = document.getElementById("roadmapPhases");

    button.disabled = true;
    button.textContent = "Generating roadmap...";

    loading.hidden = false;
    error.hidden = true;
    results.hidden = true;

    try {

        const response = await fetch("/career/roadmap", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                career_id: careerId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to generate roadmap.");
        }

        const roadmap = data.roadmap;

        document.getElementById("roadmapTitle").textContent =
            roadmap.career + " Learning Roadmap";

        document.getElementById("roadmapOverview").textContent =
            roadmap.overview || "";

        document.getElementById("roadmapDuration").textContent =
            roadmap.duration + " · " + roadmap.weekly_hours;

        phasesContainer.replaceChildren();

        roadmap.phases.forEach(phase => {

            const card = document.createElement("article");
            card.className = "roadmap-phase";

            const heading = document.createElement("h3");
            heading.textContent = phase.phase + " · " + phase.title;

            const weeks = document.createElement("p");
            weeks.className = "roadmap-weeks";
            weeks.textContent = phase.weeks;

            const goalHeading = document.createElement("h4");
            goalHeading.textContent = "Learning goal";

            const goal = document.createElement("p");
            goal.textContent = phase.goal;

            const skillsHeading = document.createElement("h4");
            skillsHeading.textContent = "Skills to develop";

            const skills = document.createElement("p");
            skills.textContent = Array.isArray(phase.skills)
                ? phase.skills.join(" · ")
                : "";

            const tasksHeading = document.createElement("h4");
            tasksHeading.textContent = "Actionable tasks";

            const tasks = document.createElement("ul");

            if (Array.isArray(phase.tasks)) {
                phase.tasks.forEach(task => {
                    const li = document.createElement("li");
                    li.textContent = task;
                    tasks.appendChild(li);
                });
            }

            const projectHeading = document.createElement("h4");
            projectHeading.textContent = "Practical project";

            const project = document.createElement("p");
            project.textContent = phase.project || "";

            card.append(
                heading,
                weeks,
                goalHeading,
                goal,
                skillsHeading,
                skills,
                tasksHeading,
                tasks,
                projectHeading,
                project
            );

            phasesContainer.appendChild(card);
        });

        results.hidden = false;

        results.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (err) {

        error.textContent = err.message;
        error.hidden = false;

    } finally {

        loading.hidden = true;
        button.disabled = false;
        button.textContent = "Build My Roadmap →";

    }
}

// AI PROJECT RECOMMENDATIONS

async function generateProjects(careerId, button) {

    const section = document.getElementById("projectSection");
    const loading = document.getElementById("projectLoading");
    const error = document.getElementById("projectError");
    const title = document.getElementById("projectTitle");
    const introduction = document.getElementById("projectIntroduction");
    const cards = document.getElementById("projectCards");

    button.disabled = true;
    button.textContent = "Finding projects...";

    section.hidden = false;
    loading.hidden = false;
    error.hidden = true;
    cards.replaceChildren();

    try {

        const response = await fetch("/career/projects", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                career_id: careerId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Unable to generate projects."
            );
        }

        if (!Array.isArray(data.projects) || data.projects.length !== 4) {
            throw new Error("Invalid project recommendations received.");
        }

        title.textContent = "Projects for Your Career";
        introduction.textContent = data.introduction || "";

        data.projects.forEach(project => {

            const card = document.createElement("article");
            card.className = "project-card";

            const difficulty = document.createElement("span");
            difficulty.className = "project-difficulty";
            difficulty.textContent = project.difficulty;

            const heading = document.createElement("h4");
            heading.textContent = project.title;

            const description = document.createElement("p");
            description.textContent = project.description;

            const skillsHeading = document.createElement("h5");
            skillsHeading.textContent = "Skills developed";

            const skills = document.createElement("p");
            skills.textContent = Array.isArray(project.skills)
                ? project.skills.join(" · ")
                : "";

            const toolsHeading = document.createElement("h5");
            toolsHeading.textContent = "Tools and technologies";

            const tools = document.createElement("p");
            tools.textContent = Array.isArray(project.tools)
                ? project.tools.join(" · ")
                : "";

            const deliverablesHeading = document.createElement("h5");
            deliverablesHeading.textContent = "Expected outcomes";

            const deliverables = document.createElement("ul");

            if (Array.isArray(project.deliverables)) {
                project.deliverables.forEach(item => {
                    const li = document.createElement("li");
                    li.textContent = item;
                    deliverables.appendChild(li);
                });
            }

            card.append(
                difficulty,
                heading,
                description,
                skillsHeading,
                skills,
                toolsHeading,
                tools,
                deliverablesHeading,
                deliverables
            );

            cards.appendChild(card);
        });

        section.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (err) {

        error.textContent = err.message;
        error.hidden = false;

    } finally {

        loading.hidden = true;
        button.disabled = false;
        button.textContent = "Find Projects →";

    }
}
