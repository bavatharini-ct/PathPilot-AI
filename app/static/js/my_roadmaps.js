
document.addEventListener("DOMContentLoaded", () => {
    const roadmapList = document.getElementById("roadmapList");
    const loadingMessage = document.getElementById("loadingMessage");
    const errorMessage = document.getElementById("errorMessage");
    const emptyMessage = document.getElementById("emptyMessage");
    const detailSection = document.getElementById("detailSection");

    let currentRoadmap = null;
    let roadmapsCache = [];

    function createElement(tag, className, text) {
        const element = document.createElement(tag);

        if (className) element.className = className;
        if (text !== undefined) element.textContent = text;

        return element;
    }

    function updateDashboardStats() {
        const completed = roadmapsCache.reduce(
            (sum, roadmap) => sum + roadmap.completed_tasks, 0
        );

        const total = roadmapsCache.reduce(
            (sum, roadmap) => sum + roadmap.total_tasks, 0
        );

        document.getElementById("totalRoadmaps").textContent =
            roadmapsCache.length;

        document.getElementById("completedTasks").textContent = completed;
        document.getElementById("remainingTasks").textContent =
            total - completed;
    }

    async function loadRoadmaps(showLoading = true) {
        if (showLoading) loadingMessage.hidden = false;

        errorMessage.hidden = true;
        emptyMessage.hidden = true;

        try {
            const response = await fetch("/career/my-roadmaps");
            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(data.message || "Unable to load your roadmaps.");
            }

            loadingMessage.hidden = true;
            roadmapsCache = data.roadmaps || [];

            updateDashboardStats();

            roadmapList.replaceChildren();

            if (roadmapsCache.length === 0) {
                emptyMessage.hidden = false;
                return;
            }

            roadmapsCache.forEach((roadmap) => {
                const card = createElement("article", "roadmap-card");
                card.dataset.roadmapId = roadmap.id;

                const title = createElement(
                    "h3", "", roadmap.career_title
                );

                const overview = createElement(
                    "p", "",
                    roadmap.overview || "Your personalised learning journey."
                );

                const progressInfo = createElement(
                    "div", "card-progress-info"
                );

                const count = createElement(
                    "span", "card-task-count",
                    `${roadmap.completed_tasks} of ${roadmap.total_tasks} tasks completed`
                );

                const percentage = createElement(
                    "strong", "card-percentage",
                    `${roadmap.progress}%`
                );

                progressInfo.append(count, percentage);

                const track = createElement("div", "progress-track");
                const fill = createElement("div", "progress-fill");

                fill.style.width = `${roadmap.progress}%`;
                track.appendChild(fill);

                const button = createElement(
                    "button", "view-roadmap-btn",
                    "View learning journey"
                );

                button.type = "button";

                button.addEventListener("click", () => {
                    loadRoadmapDetails(roadmap.id);
                });

                card.append(title, overview, progressInfo, track, button);
                roadmapList.appendChild(card);
            });

        } catch (error) {
            loadingMessage.hidden = true;
            errorMessage.textContent = error.message;
            errorMessage.hidden = false;
        }
    }

    async function loadRoadmapDetails(roadmapId, shouldScroll = true) {
        errorMessage.hidden = true;

        try {
            const response = await fetch(
                `/career/my-roadmaps/${roadmapId}`
            );

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(
                    data.message || "Unable to load this roadmap."
                );
            }

            currentRoadmap = data.roadmap;

            renderRoadmapDetails(currentRoadmap);
            detailSection.hidden = false;

            if (shouldScroll) {
                detailSection.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }

        } catch (error) {
            errorMessage.textContent = error.message;
            errorMessage.hidden = false;
        }
    }

    function renderRoadmapDetails(roadmap) {
        document.getElementById("detailTitle").textContent =
            roadmap.career_title;

        document.getElementById("detailOverview").textContent =
            roadmap.overview || "";

        const tasks = roadmap.tasks || [];

        updateDetailProgress(tasks);

        const phaseList = document.getElementById("taskList");
        phaseList.replaceChildren();

        const phases = {};

        tasks.forEach(task => {
            if (!phases[task.phase_number]) {
                phases[task.phase_number] = [];
            }

            phases[task.phase_number].push(task);
        });

        Object.keys(phases)
            .sort((a, b) => Number(a) - Number(b))
            .forEach(number => {
                const phaseTasks = phases[number];
                const firstTask = phaseTasks[0];

                const phaseCard = createElement("article", "phase-card");

                phaseCard.appendChild(
                    createElement("h3", "", firstTask.phase_title)
                );

                phaseCard.appendChild(
                    createElement("p", "phase-weeks", firstTask.weeks || "")
                );

                phaseCard.appendChild(
                    createElement("p", "phase-goal", firstTask.learning_goal || "")
                );

                phaseTasks.forEach(task => {
                    const item = createElement(
                        "div",
                        `task-item${task.is_completed ? " completed" : ""}`
                    );

                    const checkbox = document.createElement("input");

                    checkbox.type = "checkbox";
                    checkbox.checked = task.is_completed;
                    checkbox.setAttribute(
                        "aria-label", "Mark task as completed"
                    );

                    const content = createElement("div", "task-content");

                    content.appendChild(
                        createElement(
                            "strong",
                            "",
                            task.task_description || task.task_title
                        )
                    );

                    item.append(checkbox, content);

                    checkbox.addEventListener("change", () => {
                        updateTask(task.id, checkbox.checked, checkbox, item);
                    });

                    phaseCard.appendChild(item);
                });

                if (firstTask.project) {
                    const project = createElement("div", "project-box");

                    project.appendChild(
                        createElement("strong", "", "Practical project")
                    );

                    project.appendChild(
                        createElement("span", "", firstTask.project)
                    );

                    phaseCard.appendChild(project);
                }

                phaseList.appendChild(phaseCard);
            });
    }

    function updateDetailProgress(tasks) {
        const completed = tasks.filter(
            task => task.is_completed
        ).length;

        const percentage = tasks.length
            ? Math.round((completed / tasks.length) * 100)
            : 0;

        document.getElementById("progressPercentage").textContent =
            `${percentage}%`;

        document.getElementById("progressBar").style.width =
            `${percentage}%`;

        document.getElementById("progressCount").textContent =
            `${completed} of ${tasks.length} tasks completed`;
    }

    function updateRoadmapCard(roadmap) {
        const card = roadmapList.querySelector(
            `[data-roadmap-id="${roadmap.id}"]`
        );

        if (!card) return;

        const completed = roadmap.tasks.filter(
            task => task.is_completed
        ).length;

        const total = roadmap.tasks.length;

        const percentage = total
            ? Math.round((completed / total) * 100)
            : 0;

        card.querySelector(".card-task-count").textContent =
            `${completed} of ${total} tasks completed`;

        card.querySelector(".card-percentage").textContent =
            `${percentage}%`;

        card.querySelector(".progress-fill").style.width =
            `${percentage}%`;

        const cachedRoadmap = roadmapsCache.find(
            item => item.id === roadmap.id
        );

        if (cachedRoadmap) {
            cachedRoadmap.completed_tasks = completed;
            cachedRoadmap.total_tasks = total;
            cachedRoadmap.progress = percentage;
        }
    }

    async function updateTask(taskId, isCompleted, checkbox, item) {
        checkbox.disabled = true;
        errorMessage.hidden = true;

        try {
            const response = await fetch(
                `/career/roadmap/task/${taskId}`,
                {
                    method: "PATCH",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        is_completed: isCompleted
                    })
                }
            );

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(
                    data.message || "Unable to update task."
                );
            }

            // Update only the selected task.
            item.classList.toggle("completed", isCompleted);

            const task = currentRoadmap.tasks.find(
                task => task.id === taskId
            );

            if (task) {
                task.is_completed = isCompleted;
            }

            // Update progress without rebuilding the task list.
            updateDetailProgress(currentRoadmap.tasks);

            // Update the corresponding roadmap card in place.
            updateRoadmapCard(currentRoadmap);

            // Update dashboard totals in place.
            updateDashboardStats();

        } catch (error) {
            checkbox.checked = !isCompleted;

            errorMessage.textContent = error.message;
            errorMessage.hidden = false;

        } finally {
            checkbox.disabled = false;
        }
    }

    loadRoadmaps();
});
