# alternance-agent

Outil personnel (prototype en cours de développement) pour préparer mes candidatures en alternance : à partir d'un profil structuré, il génère un CV d'une page adapté à chaque offre.

## Principe

1. **Profil** : toutes mes informations vérifiées sont dans un fichier YAML (`data/profile.yaml`).
2. **Variante** : pour chaque offre, un fichier YAML (`data/variants/<nom>.yaml`) sélectionne et reformule uniquement ce qui est pertinent, sans inventer de compétences.
3. **Génération** : un gabarit Jinja2 produit un CV HTML d'une page, exporté ensuite en PDF depuis le navigateur.

## Vie privée

Le dossier `data/` (profil, variantes) et le dossier `output/` (CV et lettres générés) sont exclus de Git via `.gitignore`. Aucune donnée personnelle n'est versionnée.

## Technologies

Python 3.12, PyYAML, Jinja2, HTML/CSS.

## Utilisation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\build_cv.py default
```

La commande lit `data/variants/default.yaml` et écrit `output/cv_default.html`.

## Statut et prochaines étapes

- [x] Chargement du profil
- [x] Génération d'un CV d'une page à partir d'une variante
- [ ] Fichier d'exemple avec des données fictives
- [ ] Génération de lettres de motivation
- [ ] Récupération des offres depuis des sources officielles (API)
