document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".js-delete").forEach((link) => {
        link.addEventListener("click", (event) => {
            if (!window.confirm("Voulez-vous ouvrir la page de confirmation de suppression ?")) {
                event.preventDefault();
            }
        });
    });

    document.querySelectorAll("form").forEach((form) => {
        form.addEventListener("submit", () => {
            const submitButton = form.querySelector('button[type="submit"]');
            if (submitButton) {
                submitButton.disabled = true;
            }
        });
    });

    const passwordInput = document.querySelector('#password');
    if (passwordInput) {
        const toggleButton = document.createElement("button");
        toggleButton.type = "button";
        toggleButton.className = "password-toggle";
        toggleButton.textContent = "Afficher";

        toggleButton.addEventListener("click", () => {
            const visible = passwordInput.type === "text";
            passwordInput.type = visible ? "password" : "text";
            toggleButton.textContent = visible ? "Afficher" : "Masquer";
        });

        passwordInput.insertAdjacentElement("afterend", toggleButton);
    }
});
