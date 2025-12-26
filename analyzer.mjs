document.getElementById("analyze-repo-btn").addEventListener("click", async () => {
  const repo = document.getElementById("repo-link-input").value;

  if (!repo) {
    alert("Enter GitHub repo URL");
    return;
  }

  try {
    const res = await fetch("http://127.0.0.1:8000/analyze-repo", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ repo_url: repo })
    });

    const data = await res.json();
    if (data.error) {
      alert(`Analyzer error: ${data.error}`);
      return;
    }

    // Normalize backend response into the shape expected by analyzer-results.mjs
    const analysis = {
      repo_url: data.url || repo,
      detected_stack: [],
      suggestions: [],
      overall_score: 0,
      raw: data
    };

    if (data.language) analysis.detected_stack.push(data.language);
    if (data.description) analysis.suggestions.push(`Repo description: ${data.description}`);

    // simple heuristics for suggestions and score
    const stars = Number(data.stars || 0);
    const forks = Number(data.forks || 0);
    if (stars < 10) analysis.suggestions.push("Increase visibility: add README, license, examples");
    if (!data.language) analysis.suggestions.push("Add language-specific files (e.g., requirements.txt or package.json)");

    // overall score: base 50 + normalized stars/forks, capped 100
    analysis.overall_score = Math.min(100, Math.round(50 + Math.log10(Math.max(1, stars)) * 10 + Math.log10(Math.max(1, forks)) * 5));

    localStorage.setItem("repoAnalysis", JSON.stringify(analysis));
    window.location.href = "analyzer-results.html";
  } catch (err) {
    console.error(err);
    alert("Analyzer backend error");
  }
});
