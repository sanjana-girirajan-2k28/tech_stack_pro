def generate_roadmap(category, scale, budget="medium"):
    """Generate a personalized development roadmap based on project type, scale, and budget.
    
    Args:
        category: Project category (web, mobile, ai, etc.)
        scale: Project scale (beginner, intermediate, advanced)
        budget: Budget level (low, medium, high)
    
    Returns:
        List of roadmap phases with details
    """
    roadmap = []
    
    # Phase 1: Planning & Research (all projects)
    planning_details = [
        "Define project scope and objectives",
        "Identify target users and use cases",
    ]
    
    if scale in ["intermediate", "advanced"]:
        planning_details.extend([
            "Create wireframes and mockups",
            "Design system architecture",
            "Plan database schema"
        ])
    
    if scale == "advanced":
        planning_details.extend([
            "Performance and scalability requirements",
            "Security threat modeling",
            "Disaster recovery planning"
        ])
    
    if budget == "high":
        planning_details.append("Conduct competitive analysis and market research")
    
    roadmap.append({
        "phase": "Phase 1: Planning & Requirements",
        "details": planning_details
    })
    
    # Phase 2: Environment & Setup (category-specific)
    setup_details = ["Set up development environment", "Initialize version control (Git)"]
    
    if category == "web":
        setup_details.extend([
            "Configure build tools and bundlers",
            "Set up Node.js/Python environment",
            "Configure CSS preprocessors if needed"
        ])
    elif category == "mobile":
        setup_details.extend([
            "Install mobile SDK and emulator",
            "Configure build system (Gradle/Xcode)",
            "Set up testing devices/simulators"
        ])
    elif category in ["ai", "data-science"]:
        setup_details.extend([
            "Set up Python/R environment",
            "Configure Jupyter notebooks",
            "Set up data pipeline infrastructure"
        ])
    elif category == "cloud":
        setup_details.extend([
            "Create cloud account and projects",
            "Configure CI/CD pipelines",
            "Set up infrastructure-as-code (Terraform)"
        ])
    elif category == "gaming":
        setup_details.extend([
            "Install game engine",
            "Configure graphics and physics settings",
            "Set up version control for assets"
        ])
    
    if scale == "advanced":
        setup_details.append("Set up monitoring and logging infrastructure")
    
    roadmap.append({
        "phase": "Phase 2: Development Environment Setup",
        "details": setup_details
    })
    
    # Phase 3: Core Development (category-specific)
    dev_details = []
    
    if category == "web":
        dev_details = [
            "Implement frontend UI components",
            "Develop backend API endpoints",
            "Create database models and migrations"
        ]
        if scale == "intermediate":
            dev_details.append("Implement authentication and authorization")
        if scale == "advanced":
            dev_details.extend([
                "Implement caching layer (Redis)",
                "Set up real-time features (WebSockets)",
                "Implement search functionality"
            ])
    
    elif category == "mobile":
        dev_details = [
            "Implement core UI screens",
            "Integrate native APIs (camera, location, etc.)",
            "Implement local storage/database"
        ]
        if scale == "intermediate":
            dev_details.append("Set up push notifications")
        if scale == "advanced":
            dev_details.extend([
                "Implement offline-first synchronization",
                "Performance optimization and battery management",
                "Implement analytics tracking"
            ])
    
    elif category in ["ai", "data-science"]:
        dev_details = [
            "Data collection and preprocessing",
            "Exploratory Data Analysis (EDA)",
            "Feature engineering and selection"
        ]
        if scale == "intermediate":
            dev_details.extend([
                "Model training and evaluation",
                "Hyperparameter tuning"
            ])
        if scale == "advanced":
            dev_details.extend([
                "Model ensemble and optimization",
                "Implement production inference pipeline",
                "Set up model versioning and registry"
            ])
    
    elif category == "gaming":
        dev_details = [
            "Implement core gameplay mechanics",
            "Design and model game assets",
            "Implement physics and collision detection"
        ]
        if scale == "intermediate":
            dev_details.extend([
                "Implement UI/UX systems",
                "Add sound and music",
                "Implement basic AI for NPCs"
            ])
        if scale == "advanced":
            dev_details.extend([
                "Implement advanced graphics (shaders, effects)",
                "Implement multiplayer/networking",
                "Performance optimization and profiling"
            ])
    
    elif category == "cloud":
        dev_details = [
            "Set up compute resources (VMs/Containers)",
            "Configure networking and load balancing",
            "Deploy databases and storage"
        ]
        if scale == "intermediate":
            dev_details.extend([
                "Configure auto-scaling policies",
                "Set up backup and disaster recovery"
            ])
        if scale == "advanced":
            dev_details.extend([
                "Implement service mesh (Istio/Linkerd)",
                "Set up advanced monitoring and alerting",
                "Configure multi-region deployment"
            ])
    
    elif category == "cyber-security":
        dev_details = [
            "Conduct vulnerability assessments",
            "Perform penetration testing",
            "Create security testing reports"
        ]
        if scale == "intermediate":
            dev_details.extend([
                "Implement security fixes",
                "Set up automated security scanning"
            ])
        if scale == "advanced":
            dev_details.extend([
                "Implement SIEM and threat monitoring",
                "Conduct red team exercises",
                "Develop incident response procedures"
            ])
    
    elif category == "desktop":
        dev_details = [
            "Implement main application windows",
            "Implement business logic",
            "Integrate system APIs"
        ]
        if scale == "intermediate":
            dev_details.append("Implement user preferences and settings")
        if scale == "advanced":
            dev_details.extend([
                "Implement plugin architecture",
                "Implement auto-update system",
                "Performance optimization"
            ])
    
    elif category == "rdbms":
        dev_details = [
            "Design and normalize database schema",
            "Create tables and indexes",
            "Implement stored procedures and triggers"
        ]
        if scale == "intermediate":
            dev_details.extend([
                "Set up replication and backups",
                "Implement data security features"
            ])
        if scale == "advanced":
            dev_details.extend([
                "Implement sharding and partitioning",
                "Set up high availability cluster",
                "Performance tuning and optimization"
            ])
    
    elif category == "custom":
        dev_details = [
            "Implement core functionality",
            "Build supporting modules",
            "Integrate external services/APIs"
        ]
    
    roadmap.append({
        "phase": "Phase 3: Core Development & Implementation",
        "details": dev_details
    })
    
    # Phase 4: Testing & Quality Assurance
    testing_details = [
        "Unit testing",
        "Integration testing"
    ]
    
    if scale in ["intermediate", "advanced"]:
        testing_details.extend([
            "End-to-end testing",
            "Performance testing",
            "Security testing"
        ])
    
    if category in ["mobile", "gaming"]:
        testing_details.append("Test on multiple devices/platforms")
    
    if scale == "advanced":
        testing_details.extend([
            "Load and stress testing",
            "Accessibility testing"
        ])
    
    roadmap.append({
        "phase": "Phase 4: Testing & Quality Assurance",
        "details": testing_details
    })
    
    # Phase 5: Deployment & Launch
    deployment_details = ["Prepare deployment environment"]
    
    if scale in ["intermediate", "advanced"]:
        deployment_details.append("Set up CI/CD pipelines")
    
    if budget in ["medium", "high"]:
        deployment_details.append("Conduct pre-launch testing and QA")
    
    if scale == "advanced":
        deployment_details.extend([
            "Set up blue-green deployment",
            "Configure rollback procedures",
            "Implement feature flags"
        ])
    
    deployment_details.extend([
        "Deploy to production",
        "Monitor deployment and fix issues"
    ])
    
    roadmap.append({
        "phase": "Phase 5: Deployment & Launch",
        "details": deployment_details
    })
    
    # Phase 6: Post-Launch (intermediate & advanced only)
    if scale in ["intermediate", "advanced"]:
        postlaunch_details = [
            "Monitor system performance and health",
            "Fix bugs and issues reported by users",
            "Analyze user feedback and metrics"
        ]
        
        if scale == "advanced":
            postlaunch_details.extend([
                "Optimize based on usage patterns",
                "Plan and implement new features",
                "Conduct security audits",
                "Scale infrastructure as needed"
            ])
        
        if budget == "high":
            postlaunch_details.append("Provide 24/7 support and SLA monitoring")
        
        roadmap.append({
            "phase": "Phase 6: Post-Launch Monitoring & Optimization",
            "details": postlaunch_details
        })
    
    # Phase 7: Growth & Scaling (advanced projects)
    if scale == "advanced":
        growth_details = [
            "Implement advanced analytics",
            "Plan scalability architecture",
            "Develop long-term product roadmap"
        ]
        
        if category in ["web", "mobile", "cloud"]:
            growth_details.extend([
                "Plan for multi-region deployment",
                "Implement caching and CDN strategies"
            ])
        
        if category in ["ai", "data-science"]:
            growth_details.extend([
                "Improve model accuracy and efficiency",
                "Scale data pipeline for larger datasets",
                "Implement continuous model retraining"
            ])
        
        if budget == "high":
            growth_details.extend([
                "Plan enterprise features",
                "Expand team and processes"
            ])
        
        roadmap.append({
            "phase": "Phase 7: Growth, Scaling & Innovation",
            "details": growth_details
        })
    
    return roadmap
