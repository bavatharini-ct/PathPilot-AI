
document.addEventListener("DOMContentLoaded", () => {
    const toggleButtons = document.querySelectorAll(".toggle-password");

    toggleButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const target = document.getElementById(button.dataset.target);

            if (!target) return;

            const showPassword = target.type === "password";

            target.type = showPassword ? "text" : "password";
            button.textContent = showPassword ? "Hide" : "Show";

            button.setAttribute(
                "aria-label",
                showPassword ? "Hide password" : "Show password"
            );
        });
    });
});
