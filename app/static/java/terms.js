document.addEventListener("DOMContentLoaded", function() {
    // Check if the user has already accepted the terms
    const hasAcceptedTerms = localStorage.getItem("acceptedTerms");

    if (!hasAcceptedTerms) {
        // Show the terms modal on first page load
        const termsModal = document.getElementById("terms-modal");
        termsModal.style.display = "block";
    }
});

function closeTermsModal() {
    const termsModal = document.getElementById("terms-modal");
    termsModal.style.display = "none";
}

function acceptTerms() {
    // Logic to handle acceptance of terms
    closeTermsModal();
    // Save the acceptance status in localStorage
    localStorage.setItem("acceptedTerms", "true");
}
