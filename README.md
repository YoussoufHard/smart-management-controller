# Smart Management Controller

Assistant intelligent de contrôle de gestion utilisant Streamlit, logique métier et IA décisionnelle.

## Description

Ce projet transforme la comptabilité traditionnelle en un système d'information interactif. L'outil automatise les calculs de contrôle de gestion, interprète les résultats et aide le manager à prendre des décisions stratégiques.

## Fonctionnalités

- **Hiérarchie des coûts** : Calcul et visualisation des coûts d'achat, production et revient.
- **Effet de levier financier** : Analyse de la rentabilité financière avec interprétation IA.
- **Analyse DAS** : Coûts par activité (Direct Activity-based costing).
- **Simulation** : Simulation de l'effet de levier avec différentes dettes.
- **Rapports automatiques** : Génération de rapports texte.
- **Exports** : PDF et Excel pour les résultats.
- **Graphiques** : Visualisations avec Matplotlib.

## Architecture

- `app.py` : Interface Streamlit (frontend)
- `controller.py` : Logique métier de contrôle de gestion
- `ai_decision.py` : Logique IA pour interprétations et recommandations

## Installation

1. Cloner le repository.
2. Installer les dépendances : `pip install -r requirements.txt`
3. Lancer l'application : `streamlit run app.py`

## Utilisation

Sélectionnez une analyse dans le menu latéral et remplissez les champs requis. L'IA fournit automatiquement des interprétations et recommandations.

## Technologies

- Python
- Streamlit
- Pandas
- Matplotlib
- FPDF
- OpenPyXL