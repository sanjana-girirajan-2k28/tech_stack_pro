// categories.mjs

document.addEventListener('DOMContentLoaded', () => {
    const BACKEND_URL = "http://127.0.0.1:8000";

    const categories = [
        { name: 'AI/ML', icon: 'fas fa-brain', value: 'ai' },
        { name: 'Web Application', icon: 'fas fa-globe', value: 'web' },
        { name: 'Mobile Application', icon: 'fas fa-mobile-alt', value: 'mobile' },
        { name: 'Game Development', icon: 'fas fa-gamepad', value: 'gaming' },
        { name: 'Data Science/Big Data', icon: 'fas fa-chart-line', value: 'data-science' },
        { name: 'Cybersecurity', icon: 'fas fa-shield-alt', value: 'cyber-security' },
        { name: 'Cloud Computing', icon: 'fas fa-cloud', value: 'cloud' },
        { name: 'Desktop Software', icon: 'fas fa-desktop', value: 'desktop' },
        { name: 'RDBMS / Data Store', icon: 'fas fa-database', value: 'rdbms' },
        { name: 'Custom / Other', icon: 'fas fa-code-branch', value: 'custom' },
    ];

    const categoryGrid = document.getElementById('category-grid');
    const form = document.getElementById('project-requirements-form');

    const renderCategories = () => {
        categoryGrid.innerHTML = '';
        categories.forEach(category => {
            const button = document.createElement('button');
            button.className = 'category-button';
            button.type = 'button';
            button.dataset.value = category.value;
            button.innerHTML = `<i class="${category.icon}"></i> <span>${category.name}</span>`;

            button.addEventListener('click', (e) => {
                document.querySelectorAll('.category-button')
                    .forEach(btn => btn.classList.remove('selected'));
                e.currentTarget.classList.add('selected');
            });

            categoryGrid.appendChild(button);
        });
    };

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        const projectType = document.getElementById('project-type').value.trim();
        const projectDescription = document.getElementById('project-description').value.trim();
        const selectedCategory = document.querySelector('.category-button.selected')?.dataset.value;
        const projectScale = document.getElementById('project-scale').value;
        const budgetRange = document.getElementById('budget-range').value;

        if (!projectType || !selectedCategory || !projectScale || !budgetRange) {
            alert('Please fill in all required fields.');
            return;
        }

        // ✅ ONLY send what backend expects
        const backendPayload = {
            category: selectedCategory,
            scale: projectScale,
            budget: budgetRange,
            features: []
        };

        try {
            const response = await fetch(`${BACKEND_URL}/recommend`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(backendPayload)
            });

            if (!response.ok) {
                throw new Error("Backend error");
            }

            const backendResult = await response.json();

            // ✅ Store extra UI info locally (not sent to backend)
            localStorage.setItem("techResult", JSON.stringify({
                projectType,
                description: projectDescription,
                category: selectedCategory,
                scale: projectScale,
                budget: budgetRange,
                ...backendResult
            }));

            window.location.href = "results.html";

        } catch (error) {
            console.error(error);
            alert("Unable to connect to backend. Please ensure backend is running.");
        }
    });

    renderCategories();
});
