"""
main.py

Point d'entrée du projet.
"""

from pathlib import Path

from cards import cards
from deck_builder import build


# Création du dossier output s'il n'existe pas
Path("output").mkdir(exist_ok=True)

# Génération du deck
build(
    cards=cards,
    deck_name="MP - Filtrage analogique",
    output_file="output/Filtrage_Analogique.apkg"
)

print("\nTerminé !")