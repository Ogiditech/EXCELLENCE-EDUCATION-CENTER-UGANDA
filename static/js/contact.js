// Contact/enquiry form handling with client-side validation and fetch to Flask API
document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("enquiryForm");
  if (!form) return;

  const statusEl = document.getElementById("formStatus");

  // Preselect program from ?program=slug query string
  const params = new URLSearchParams(window.location.search);
  const preselect = params.get("program");
  if (preselect) {
    const select = document.getElementById("program");
    if (select) select.value = preselect;
  }

  function clearErrors() {
    form.querySelectorAll(".error").forEach((el) => (el.textContent = ""));
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    clearErrors();
    statusEl.textContent = "";
    statusEl.className = "form-status";

    const payload = {
      full_name: form.full_name.value.trim(),
      email: form.email.value.trim(),
      phone: form.phone.value.trim(),
      program: form.program.value,
      message: form.message.value.trim(),
    };

    const submitBtn = form.querySelector("button[type=submit]");
    submitBtn.disabled = true;
    submitBtn.textContent = "Sending...";

    try {
      const res = await fetch("/api/enquiries", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();

      if (!res.ok) {
        if (data.errors) {
          Object.entries(data.errors).forEach(([field, msg]) => {
            const errEl = form.querySelector(`[data-error="${field}"]`);
            if (errEl) errEl.textContent = msg;
          });
        }
        statusEl.textContent = "Please fix the errors above and try again.";
        statusEl.classList.add("error");
      } else {
        statusEl.textContent = data.message;
        statusEl.classList.add("success");
        form.reset();
      }
    } catch (err) {
      statusEl.textContent = "Network error. Please try again later.";
      statusEl.classList.add("error");
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Send Enquiry";
    }
  });
});
