// Shows thumbnails for any file input marked with data-preview.
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("input[type=file][data-preview]").forEach(function (input) {
    const box = document.createElement("div");
    box.className = "preview-box";
    input.insertAdjacentElement("afterend", box);

    input.addEventListener("change", function () {
      box.innerHTML = "";
      Array.from(input.files).forEach(function (file) {
        if (!file.type.startsWith("image/")) return;
        const img = document.createElement("img");
        img.src = URL.createObjectURL(file);
        img.alt = "Selected image preview";
        box.appendChild(img);
      });
    });
  });
});