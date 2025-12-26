// recommend.mjs
// This file sends user input to FastAPI backend and stores the response

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("project-requirements-form");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    // ---- Collect values from form ----
    const categoryBtn = document.querySelector(".category-button.selected");

    if (!categoryBtn) {
      alert("Please select a category");
      return;
    }

    const payload = {
      category: categoryBtn.dataset.value,
      scale: document.getElementById("project-scale").value,
      budget: document.getElementById("budget-range").value,
      features: [] // optional future use
    };

    try {
      const response = await fetch("http://127.0.0.1:8000/recommend", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        throw new Error("Backend error");
      }

      const data = await response.json();

      // ---- Save result for results.html ----
      localStorage.setItem("techResult", JSON.stringify({
        projectType: document.getElementById("project-type").value,
        category: payload.category,
        scale: payload.scale,
        budget: payload.budget,
        tech_stack: data.tech_stack || [],
        roadmap: data.roadmap || [],
        message: data.message || ""
      }));


      // ---- Redirect to results page ----
      window.location.href = "results.html";

    } catch (error) {
      console.error(error);
      alert("Failed to connect to backend. Is it running?");
    }
  });
});
