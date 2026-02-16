// ===============================
// SEARCH FUNCTIONALITY FOR SOCIETY PAGE
// (Works with your existing HTML)
// ===============================

// Wait until page is fully loaded
document.addEventListener("DOMContentLoaded", function () {

    // Get search input (by placeholder, since no id is used)
    const searchInput = document.querySelector(
        'input[placeholder="Search society name..."]'
    );

    // Get all society cards
    const societyCards = document.querySelectorAll(".grid-container .card");

    // Safety check
    if (!searchInput) return;

    // Search on typing
    searchInput.addEventListener("keyup", function () {
        const searchValue = searchInput.value.toLowerCase();

        societyCards.forEach(card => {
            const societyName = card.querySelector("h3").innerText.toLowerCase();

            if (societyName.includes(searchValue)) {
                card.style.display = "block";
            } else {
                card.style.display = "none";
            }
        });
    });
});
