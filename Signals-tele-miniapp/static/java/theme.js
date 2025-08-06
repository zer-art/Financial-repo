document.addEventListener("DOMContentLoaded", function () {
    const toggleSwitch = document.getElementById("themeToggle");
    const body = document.body;

    // Function to apply fade effect
    function applyFadeEffect(callback) {
        body.classList.add("fade-effect");
        setTimeout(() => {
            callback();
            body.classList.remove("fade-effect");
        }, 300); // Adjust delay slightly less than the theme switch duration
    }

    // Load saved theme
    if (localStorage.getItem("theme") === "dark") {
        body.classList.add("dark-theme");
        toggleSwitch.checked = true;
    } else {
        body.classList.add("light-theme");
    }

    // Toggle theme with smooth transition
    toggleSwitch.addEventListener("change", function () {
        applyFadeEffect(() => {
            if (this.checked) {
                body.classList.remove("light-theme");
                body.classList.add("dark-theme");
                localStorage.setItem("theme", "dark");
            } else {
                body.classList.remove("dark-theme");
                body.classList.add("light-theme");
                localStorage.setItem("theme", "light");
            }
        });
    });
});

