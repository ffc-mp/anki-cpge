"""
cards.py

Définition des cartes du chapitre.
"""

from dataclasses import dataclass


# ============================================================
# Carte Question / Réponse
# ============================================================

@dataclass
class BasicCard:

    question: str
    answer: str
    tags: list[str]


# ============================================================
# Carte Cloze
# ============================================================

@dataclass
class ClozeCard:

    text: str
    extra: str
    tags: list[str]


# ============================================================
# Liste des cartes
# ============================================================

cards = [

    BasicCard(
        question="Qu'est-ce que la fonction de transfert ?",
        answer=r"$H(j\omega)=\dfrac{U_s}{U_e}$",
        tags=["MP", "Filtrage"]
    ),

    BasicCard(
        question="Comment définit-on le gain en décibels ?",
        answer=r"$G_{dB}=20\log_{10}(G)$",
        tags=["MP", "Filtrage"]
    ),

    ClozeCard(
        text=r"Le gain en décibels vaut {{c1::\(20\log_{10}(G)\)}}.",
        extra="Définition du gain en dB.",
        tags=["MP", "Filtrage"]
    ),

    ClozeCard(
        text=r"Un passe-bas du premier ordre possède une pente de {{c1::-20 dB/décade}} à haute fréquence.",
        extra="Asymptote HF.",
        tags=["MP", "Filtrage"]
    )

]