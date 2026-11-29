
document.addEventListener("DOMContentLoaded", () => {
    const toggleButtons = document.querySelectorAll(".toggle-password");

    const passwordInput = document.getElementById("password");
    const confirmInput = document.getElementById("confirm_password");
    const passwordMessage = document.getElementById("passwordMessage");
    const form = document.getElementById("registerForm");

    // Show or hide passwords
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

    // Check whether passwords match
    function validatePasswordMatch() {
        if (!confirmInput.value) {
            passwordMessage.textContent = "";
            passwordMessage.classList.remove("success", "error");
            confirmInput.setCustomValidity("");
            return;
        }

        const matches = passwordInput.value === confirmInput.value;

        passwordMessage.textContent = matches
            ? "Passwords match."
            : "Passwords do not match.";

        passwordMessage.classList.toggle("success", matches);
        passwordMessage.classList.toggle("error", !matches);

        confirmInput.setCustomValidity(
            matches ? "" : "Passwords do not match."
        );
    }

    passwordInput.addEventListener("input", validatePasswordMatch);
    confirmInput.addEventListener("input", validatePasswordMatch);

    // Validate before submitting
    form.addEventListener("submit", (event) => {
        validatePasswordMatch();

        if (!form.checkValidity()) {
            event.preventDefault();
            form.reportValidity();
        }
    });
});
