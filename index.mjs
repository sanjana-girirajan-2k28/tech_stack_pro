// index.mjs (Homepage Logic)

document.addEventListener('DOMContentLoaded', () => {
    // Get the Primary CTA button
    const buildNowBtn = document.getElementById('build-now-btn');

    // Get the NEW Secondary CTA button for Analyze GitHub Repo
    const analyzeGitHubBtn = document.getElementById('analyze-github-btn');

    // 1. Primary CTA: Build Now -> Navigate to Categories page
    if (buildNowBtn) {
        buildNowBtn.addEventListener('click', () => {
            // Navigates to the Requirements Collection Module
            window.location.href = 'categories.html';
        });
    }

    // 2. Secondary CTA: Analyze GitHub Repository -> Navigate to Analyzer page
    if (analyzeGitHubBtn) {
        analyzeGitHubBtn.addEventListener('click', () => {
            window.location.href = 'analyzer.html';
        });
    }

    // Console log for debugging
    console.log('Homepage script loaded. Build Now and Analyze buttons are active.');
});