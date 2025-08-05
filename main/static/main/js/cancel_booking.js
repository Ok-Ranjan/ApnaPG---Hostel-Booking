document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll('.cancel-btn').forEach(function(button) {
        button.addEventListener('click', function(event) {
            if (!confirm("Are you sure you want to cancel this booking?")) {
                event.preventDefault();
            }
        });
    });
});
