"""HTML dashboard generator for discovery briefs.

Generates a single self-contained HTML file with 7 tabs,
PDF export, and professional styling.
"""

import os
from datetime import datetime

from jinja2 import Environment, FileSystemLoader

from .models import DiscoveryBrief


def get_template_dir() -> str:
    """Get the path to the templates directory."""
    return os.path.join(os.path.dirname(__file__), "templates")


def render_discovery_html(brief: DiscoveryBrief, output_path: str | None = None) -> str:
    """Render a DiscoveryBrief into a self-contained HTML dashboard.

    Args:
        brief: The completed DiscoveryBrief data model.
        output_path: Where to write the HTML file. If None, uses
                    ~/discovery-{company-slug}.html

    Returns:
        The path to the generated HTML file.
    """
    if output_path is None:
        slug = brief.company.name.lower().replace(" ", "-").replace(".", "")
        output_path = os.path.expanduser(f"~/discovery-{slug}.html")

    # Set generated timestamp
    brief.generated_at = datetime.now().strftime("%B %d, %Y at %I:%M %p")

    # Load and render template
    env = Environment(
        loader=FileSystemLoader(get_template_dir()),
        autoescape=True,
    )
    template = env.get_template("dashboard.html.j2")
    html = template.render(brief=brief)

    # Write output
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return output_path
