import sys

import yaml
from jinja2 import Environment, FileSystemLoader

from load_profile import ROOT, load_profile

TEMPLATES = ROOT / "src" / "templates"
VARIANTS = ROOT / "data" / "variants"
OUTPUT = ROOT / "output"


def load_variant(name):
    with open(VARIANTS / f"{name}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_cv(profile, variant, out_name):
    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=True)
    html = env.get_template("cv_compact.html.j2").render(p=profile, v=variant)
    OUTPUT.mkdir(exist_ok=True)
    path = OUTPUT / out_name
    path.write_text(html, encoding="utf-8")
    return path


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "default"
    path = build_cv(load_profile(), load_variant(name), f"cv_{name}.html")
    print("CV généré :", path)
