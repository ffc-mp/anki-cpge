from card_types import BasicCard, ClozeCard

cards = [

# =====================================================
# Fonction de transfert
# =====================================================

BasicCard(
    question="Qu'appelle-t-on fonction de transfert d'un filtre ?",
    answer="Le rapport complexe entre la sortie et l'entrée en régime sinusoïdal forcé : H(jω)=Us/Ue.",
    tags=["Filtrage","Définition"]
),

BasicCard(
    question="Que représente le module de H(jω) ?",
    answer="Le gain du filtre à la pulsation considérée.",
    tags=["Filtrage","Gain"]
),

BasicCard(
    question="Que représente l'argument de H(jω) ?",
    answer="Le déphasage entre la sortie et l'entrée.",
    tags=["Filtrage","Phase"]
),

ClozeCard(
    text="La fonction de transfert est définie par {{c1::H(jω)=Us/Ue}}.",
    extra="Définition fondamentale.",
    tags=["Filtrage"]
),

# =====================================================
# Gain
# =====================================================

BasicCard(
    question="Comment définit-on le gain en décibels ?",
    answer="GdB = 20 log10(G).",
    tags=["Filtrage","Décibels"]
),

ClozeCard(
    text="Le gain en décibels vaut {{c1::20 log10(G)}}.",
    extra="À connaître parfaitement.",
    tags=["Décibels"]
),

BasicCard(
    question="Quel est le gain (en dB) lorsque G = 1 ?",
    answer="0 dB.",
    tags=["Décibels"]
),

BasicCard(
    question="Quel est le gain (en dB) lorsque G = 10 ?",
    answer="+20 dB.",
    tags=["Décibels"]
),

BasicCard(
    question="Quel est le gain (en dB) lorsque G = 0,1 ?",
    answer="-20 dB.",
    tags=["Décibels"]
),

# =====================================================
# Diagramme de Bode
# =====================================================

BasicCard(
    question="Pourquoi représente-t-on souvent les fréquences sur une échelle logarithmique ?",
    answer="Pour couvrir plusieurs décades et transformer les lois de puissance en droites.",
    tags=["Bode"]
),

BasicCard(
    question="Que représente le diagramme de gain de Bode ?",
    answer="Le gain en décibels en fonction de la fréquence.",
    tags=["Bode"]
),

BasicCard(
    question="Que représente le diagramme de phase de Bode ?",
    answer="Le déphasage en fonction de la fréquence.",
    tags=["Bode"]
),

BasicCard(
    question="Que signifie une pente de −20 dB/décade ?",
    answer="Lorsque la fréquence est multipliée par 10, le gain diminue de 20 dB.",
    tags=["Bode"]
),

BasicCard(
    question="Que signifie une pente de +20 dB/décade ?",
    answer="Lorsque la fréquence est multipliée par 10, le gain augmente de 20 dB.",
    tags=["Bode"]
),

# =====================================================
# Passe-bas ordre 1
# =====================================================

BasicCard(
    question="Quel type de fréquences laisse passer un filtre passe-bas ?",
    answer="Les basses fréquences.",
    tags=["Passe-bas"]
),

BasicCard(
    question="Quelle est la pente asymptotique d'un passe-bas du premier ordre à haute fréquence ?",
    answer="-20 dB/décade.",
    tags=["Passe-bas"]
),

ClozeCard(
    text="À haute fréquence, un passe-bas du premier ordre possède une pente de {{c1::-20 dB/décade}}.",
    extra="Résultat fondamental.",
    tags=["Passe-bas"]
),

BasicCard(
    question="Quel est le gain d'un passe-bas aux très basses fréquences ?",
    answer="Il est pratiquement constant.",
    tags=["Passe-bas"]
),

BasicCard(
    question="À quoi correspond la fréquence de coupure ?",
    answer="À la limite entre la bande passante et la bande atténuée.",
    tags=["Passe-bas"]
),

# =====================================================
# Passe-haut ordre 1
# =====================================================

BasicCard(
    question="Quel type de fréquences laisse passer un filtre passe-haut ?",
    answer="Les hautes fréquences.",
    tags=["Passe-haut"]
),

BasicCard(
    question="Quelle est la pente asymptotique d'un passe-haut du premier ordre aux basses fréquences ?",
    answer="+20 dB/décade.",
    tags=["Passe-haut"]
),

ClozeCard(
    text="À basse fréquence, un passe-haut du premier ordre possède une pente de {{c1::+20 dB/décade}}.",
    extra="Résultat fondamental.",
    tags=["Passe-haut"]
),

BasicCard(
    question="Quel est le gain d'un passe-haut aux très hautes fréquences ?",
    answer="Il est pratiquement constant.",
    tags=["Passe-haut"]
),

BasicCard(
    question="Pourquoi un filtre passe-haut coupe-t-il la composante continue ?",
    answer="Parce que la fréquence nulle est en dehors de sa bande passante.",
    tags=["Passe-haut"]

),

]