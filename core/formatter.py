def format_itinerary(plan: dict) -> str:
    md = f"## Summary\n{plan['summary']}\n\n"

    for day, activities in plan.get("days", {}).items():
        md += f"### {day}\n"
        for act in activities:
            md += f"- {act}\n"
        md += "\n"

    md += "### Hotels\n"
    for h in plan.get("hotels", []):
        md += f"- {h}\n"

    md += "\n### Restaurants\n"
    for r in plan.get("restaurants", []):
        md += f"- {r}\n"

    b = plan.get("budget", {})
    md += f"\n### Budget\nTotal: INR {b.get('total', 0)}\n"

    return md
