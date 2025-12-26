document.addEventListener("DOMContentLoaded", () => {
  const data = JSON.parse(localStorage.getItem("techResult"));

  if (!data) {
    document.body.innerHTML = "<h2>No data found</h2>";
    return;
  }

  document.getElementById("results-title").textContent =
    `Tech Stack Blueprint for: ${data.projectType || "Project"}`;

  document.getElementById("metric-category").textContent = data.category;
  document.getElementById("metric-scale").textContent = data.scale;
  document.getElementById("metric-budget").textContent = data.budget;

  const stackContainer = document.getElementById("tech-stack-breakdown");
  stackContainer.innerHTML = "";

  data.tech_stack.forEach(tool => {
    const div = document.createElement("div");
    div.className = "tech-stack-card";

    div.innerHTML = `
      <h3><i class="${tool.icon}"></i> ${tool.name}</h3>
      <ul>${tool.features.map(f => `<li>${f}</li>`).join("")}</ul>
      <p>⭐ ${tool.rating}/5</p>
      <a href="${tool.link}" target="_blank">Official Docs</a>
    `;

    stackContainer.appendChild(div);
  });

  const roadmapContainer = document.getElementById("roadmap-container");
  roadmapContainer.innerHTML = "";

  if (data.roadmap && Array.isArray(data.roadmap)) {
    data.roadmap.forEach((step, i) => {
      // Handle both string steps and object steps with phase/details
      if (typeof step === "string") {
        roadmapContainer.innerHTML += `<div class="roadmap-step">${i + 1}. ${step}</div>`;
      } else if (step.phase) {
        // Backend format: { phase: "Phase X: ...", details: [...] }
        const detailsHtml = step.details && step.details.length > 0
          ? `<ul>${step.details.map(d => `<li>${d}</li>`).join("")}</ul>`
          : "";
        roadmapContainer.innerHTML += `
          <div class="roadmap-step">
            <strong>${step.phase}</strong>
            ${detailsHtml}
          </div>
        `;
      }
    });
  }

  if (data.message) {
    alert(data.message);
  }
});
