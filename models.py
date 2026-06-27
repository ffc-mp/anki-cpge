"""
models.py
Définition des modèles Anki utilisés dans le projet.
"""

import random
import genanki


# ---------------------------------------------------
# Identifiants fixes
# (ils ne doivent PAS changer entre deux générations)
# ---------------------------------------------------

BASIC_MODEL_ID = 1607392319
CLOZE_MODEL_ID = 1607392320


# ---------------------------------------------------
# Modèle Basic
# ---------------------------------------------------

basic_model = genanki.Model(

    BASIC_MODEL_ID,

    "CPGE Basic",

    fields=[
        {"name": "Question"},
        {"name": "Answer"},
    ],

    templates=[
        {
            "name": "Carte",

            "qfmt": """
<h2>{{Question}}</h2>
""",

            "afmt": """
{{FrontSide}}

<hr id="answer">

{{Answer}}
"""
        }
    ],

    css="""
.card{
    font-family:Arial;
    font-size:22px;
    text-align:left;
    padding:20px;
    background:white;
}

h2{
    color:#1E3A8A;
}

.MathJax{
    font-size:120%;
}
"""
)


# ---------------------------------------------------
# Modèle Cloze
# ---------------------------------------------------

cloze_model = genanki.Model(

    CLOZE_MODEL_ID,

    "CPGE Cloze",

    model_type=genanki.Model.CLOZE,

    fields=[
        {"name":"Text"},
        {"name":"Extra"}
    ],

    templates=[
        {
            "name":"Cloze",

            "qfmt":"""
{{cloze:Text}}
""",

            "afmt":"""
{{cloze:Text}}

<hr>

{{Extra}}
"""
        }
    ],

    css="""
.card{
    font-family:Arial;
    font-size:22px;
    padding:20px;
    background:white;
}

.MathJax{
    font-size:120%;
}
"""
)