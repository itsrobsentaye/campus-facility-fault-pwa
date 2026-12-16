document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form[action*='/toggle/'] button").forEach((button) => {
    button.addEventListener("click", (event) => {
      const action = button.getAttribute("aria-label") || "update access for this account";
      if (!window.confirm(`${action}?`)) event.preventDefault();
    });
  });

  document.querySelectorAll("input[type='file']").forEach((input) => {
    input.addEventListener("change", () => {
      const file = input.files && input.files[0];
      if (!file) return;
      const supported = ["image/jpeg", "image/png"].includes(file.type);
      const underLimit = file.size <= 5 * 1024 * 1024;
      let hint = input.closest("form")?.querySelector(".upload-hint");
      if (!hint) return;
      if (!supported || !underLimit) {
        hint.classList.add("text-danger");
        hint.lastElementChild.textContent = "Choose a JPEG or PNG image no larger than 5 MB.";
      } else {
        hint.classList.remove("text-danger");
        hint.lastElementChild.textContent = `${file.name} · ready to upload`;
      }
    });
  });
});
