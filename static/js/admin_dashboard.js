document.addEventListener("DOMContentLoaded", function () {

    const viewModal = document.getElementById("viewModal");
    const assignModal = document.getElementById("assignModal");

    // ================= VIEW MODAL =================
    document.querySelectorAll(".btn-view").forEach(button => {
        button.addEventListener("click", function () {
            document.getElementById("v_title").innerText = this.dataset.title;
            document.getElementById("v_user").innerText = this.dataset.user;
            document.getElementById("v_status").innerText = this.dataset.status;
            document.getElementById("v_assigned").innerText = this.dataset.assigned;
            document.getElementById("v_created").innerText = this.dataset.created;
            document.getElementById("v_description").innerText = this.dataset.description;

            viewModal.style.display = "block";
        });
    });

    document.getElementById("closeView").onclick = () => viewModal.style.display = "none";
    document.getElementById("closeViewBtn").onclick = () => viewModal.style.display = "none";

    // ================= ASSIGN MODAL =================
    document.querySelectorAll(".btn-assign").forEach(button => {
        button.addEventListener("click", function () {
            document.getElementById("assign_complaint_id").value = this.dataset.id;
            assignModal.style.display = "block";
        });
    });

    document.getElementById("closeAssign").onclick = () => assignModal.style.display = "none";
    document.getElementById("cancelAssign").onclick = () => assignModal.style.display = "none";

    // Close modal when clicking outside
    window.onclick = function (event) {
        if (event.target === viewModal) viewModal.style.display = "none";
        if (event.target === assignModal) assignModal.style.display = "none";
    };

});
