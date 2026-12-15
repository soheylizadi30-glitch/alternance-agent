from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT / "data" / "profile.yaml"


def load_profile(path=PROFILE_PATH):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def find_todos(node, prefix=""):
    """Return the paths of fields that still contain a placeholder."""
    todos = []
    if isinstance(node, dict):
        for key, value in node.items():
            todos += find_todos(value, f"{prefix}{key}.")
    elif isinstance(node, list):
        for i, value in enumerate(node):
            todos += find_todos(value, f"{prefix}{i}.")
    elif isinstance(node, str) and ("A_REMPLIR" in node or "A_CONFIRMER" in node):
        todos.append(prefix.rstrip("."))
    return todos


if __name__ == "__main__":
    profile = load_profile()
    print("Nom :", profile["identity"]["name"])
    print("Experiences :", len(profile["experience"]))
    print("Projets :", len(profile["projects"]))
    todos = find_todos(profile)
    if todos:
        print("A completer :", ", ".join(todos))
    else:
        print("Profil complet.")
