document.addEventListener("DOMContentLoaded", function () {
  // 1) Forms with data-loading: disable the submit button after submit (stops double posts)
  document.querySelectorAll("form[data-loading]").forEach(function (form) {
    form.addEventListener("submit", function () {
      const button = form.querySelector("button[type=submit]");
      if (button) {
        button.disabled = true;
        button.textContent = "Please wait...";
      }
    });
  });

  // 2) Budget hint (used from Phase 2): warn if min budget is above max budget.
  // The server still does the real check in the form.
  const min = document.getElementById("id_min_budget");
  const max = document.getElementById("id_max_budget");
  if (min && max) {
    const hint = document.createElement("div");
    hint.className = "form-hint";
    max.insertAdjacentElement("afterend", hint);
    const check = function () {
      const bad = min.value && max.value && parseFloat(min.value) > parseFloat(max.value);
      hint.textContent = bad ? "Minimum budget cannot be higher than maximum budget." : "";
    };
    min.addEventListener("input", check);
    max.addEventListener("input", check);
  }
});