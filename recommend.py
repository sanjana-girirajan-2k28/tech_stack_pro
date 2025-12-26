from .dataset import TECH_DATA


def recommend_tech_stack(category, scale, budget):
    category = category.lower()
    scale = scale.lower()
    budget = budget.lower()

    if category not in TECH_DATA:
        return {"message": "Category not supported"}

    cat_data = TECH_DATA[category]

    # Budget too low for advanced (explicit check retained)
    if scale == "advanced" and budget == "low":
        return {
            "message": "You will have to increase your budget preference to achieve the project",
            "recommended_budget": "medium"
        }

    # normalize dataset shape: ensure we have budget->scale mapping
    def _normalize(cat):
        if any(k in cat for k in ("low", "medium", "high")):
            return cat
        # invert scale->budget to budget->scale
        norm = {}
        for scale_k, buds in cat.items():
            if isinstance(buds, dict):
                for bud_k, val in buds.items():
                    norm.setdefault(bud_k, {})[scale_k] = val
        return norm

    norm = _normalize(cat_data)

    # helper to pick closest available key according to an ordering
    def _choose_closest(key, available, order):
        if not available:
            return None
        if key in available:
            return key
        if key in order:
            idx = order.index(key)
            for r in range(1, len(order)):
                for cand_idx in (idx - r, idx + r):
                    if 0 <= cand_idx < len(order):
                        cand = order[cand_idx]
                        if cand in available:
                            return cand
        # fallback to first available
        return next(iter(available))

    budget_order = ["low", "medium", "high"]
    scale_order = ["beginner", "intermediate", "advanced"]

    used_budget = _choose_closest(budget, list(norm.keys()), budget_order)
    if used_budget is None:
        return {"message": "No solutions for selected category"}

    used_scale = _choose_closest(scale, list(norm.get(used_budget, {}).keys()), scale_order)
    if used_scale is None:
        return {"message": "No solutions for selected scale"}

    tech_stack = norm[used_budget][used_scale]

    # import roadmap generator lazily to avoid import-time issues
    try:
        from .roadmap import generate_roadmap
        roadmap_data = generate_roadmap(category, used_scale, used_budget)
    except Exception:
        roadmap_data = []

    resp = {
        "tech_stack": tech_stack,
        "roadmap": roadmap_data
    }
    # include what was used when it differs from request
    if used_budget != budget:
        resp["recommended_budget"] = used_budget
    if used_scale != scale:
        resp["recommended_scale"] = used_scale
    return resp
