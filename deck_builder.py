"""
deck_builder.py

Construit un deck Anki à partir d'une liste de cartes.
"""

import genanki

from models import basic_model, cloze_model
from card_types import BasicCard, ClozeCard

# ---------------------------------------------------------
# ID FIXE DU DECK
# Ne jamais le modifier une fois le deck distribué.
# ---------------------------------------------------------

DECK_ID = 2059400110


def build(cards,
          deck_name="MP - Filtrage analogique",
          output_file="output/Filtrage_Analogique.apkg"):

    deck = genanki.Deck(
        DECK_ID,
        deck_name
    )

    for card in cards:

        # -------------------------------
        # Carte Question / Réponse
        # -------------------------------

        if isinstance(card, BasicCard):

            note = genanki.Note(

                model=basic_model,

                fields=[
                    card.question,
                    card.answer
                ],

                tags=card.tags
            )

            deck.add_note(note)

        # -------------------------------
        # Carte Cloze
        # -------------------------------

        elif isinstance(card, ClozeCard):

            note = genanki.Note(

                model=cloze_model,

                fields=[
                    card.text,
                    card.extra
                ],

                tags=card.tags
            )

            deck.add_note(note)

    package = genanki.Package(deck)

    package.write_to_file(output_file)

    print()
    print("=" * 40)
    print("Deck créé avec succès")
    print(output_file)
    print("=" * 40)