function deleteModal(url) {
    let modal = document.createElement("div");
    modal.className = "modal";

    modal.innerHTML = `
        <div class="modal-content">
            <h3>Do you want to delete it?</h3>
            <button onclick="confirmDelete('${url}')">Yes</button>
            <button onclick="this.parentElement.parentElement.remove()">No</button>
        </div>
    `;
    modal.addEventListener("click", function(event) {
            // only if i click the modal
            if (event.target === modal) {
                // Remove the parent div
                modal.remove();
            }
        });
    document.body.appendChild(modal);
}

function confirmDelete(url) {
    fetch(url, {
        method: "GET"
    })
    .then(response => {
        if (response.ok) {
            location.reload(); // ανανέωσε σελίδα μετά το delete
        } else {
            console.error("Delete failed");
        }
    })
    .catch(error => console.error("Error:", error));
}