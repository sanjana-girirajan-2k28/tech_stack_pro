const data = JSON.parse(localStorage.getItem("repoAnalysis"));

if (!data) {
  document.body.innerHTML = "<h2 style='text-align:center; margin-top:50px;'>No analysis data found</h2>";
  throw new Error("No repo analysis");
}

// Set header and repo info
document.getElementById("repo-url-header").textContent = data.repo_url;
document.getElementById("repo-name").textContent = data.raw?.name || "Repository";
if (data.repo_url) {
  document.getElementById("repo-url-link").href = data.repo_url;
  document.getElementById("repo-url-link").textContent = data.repo_url.replace('https://', '');
}

// Set repository stats
document.getElementById("repo-stars").textContent = (data.raw?.stars || 0).toLocaleString();
document.getElementById("repo-language").textContent = data.raw?.language || "Unknown";
document.getElementById("repo-forks").textContent = (data.raw?.forks || 0).toLocaleString();
document.getElementById("score").textContent = data.overall_score + "%";

// Populate detected technologies
const stackList = document.getElementById("detected-stack");
if (data.detected_stack && data.detected_stack.length > 0) {
  data.detected_stack.forEach(item => {
    const div = document.createElement("div");
    div.className = "tech-badge";
    div.innerHTML = `<i class="fas fa-cube"></i> ${item}`;
    stackList.appendChild(div);
  });
} else {
  stackList.innerHTML = '<p style="color:#999; text-align:center;">No specific technologies detected</p>';
}

// Populate suggestions
const suggestionList = document.getElementById("suggestions");
if (data.suggestions && data.suggestions.length > 0) {
  data.suggestions.forEach((item, idx) => {
    const div = document.createElement("div");
    div.className = "suggestion-item";
    div.innerHTML = `
      <div class="suggestion-number">${idx + 1}</div>
      <div class="suggestion-content">
        <p>${item}</p>
      </div>
    `;
    suggestionList.appendChild(div);
  });
} else {
  suggestionList.innerHTML = '<p style="color:#999; text-align:center;">No suggestions at this time</p>';
}
