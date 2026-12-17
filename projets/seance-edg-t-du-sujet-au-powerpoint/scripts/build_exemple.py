# -*- coding: utf-8 -*-
"""
Support de demonstration : une diapositive par composant, sur un contenu qui decrit la
methode elle-meme. Sert de modele de script de production (a copier puis adapter) et de
test de non-regression de la bibliotheque.

    python build_exemple.py [sortie.pptx]
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import components as C   # noqa: E402
import carte             # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "exemple_edgt.pptx"
SRC = "Skill préparation de séance EDG-T — charte et méthode (A)"

prs = C.new_presentation()

# 1 — titre
s = C.add_title_slide(prs, "Préparation de séance", "Démonstration des mises en page", "17 décembre 2026")
C.set_notes(s, "Diapositive de titre : logos, insigne, bande de promotion. La date est facultative.")

# 2 — plan
s = C.add_plan_slide(prs, [
    ("Le principe", ["Une slide, une idée", "Le « So What ? »"]),
    ("Les mises en page", ["Comparer", "Chiffrer", "Dérouler dans le temps", "Situer", "Arbitrer"]),
    ("La méthode", ["Cinq étapes", "Trois validations"]),
])
C.set_notes(s, "Annoncer le plan en trente secondes, sans le lire.")

# 3 — LAYOUT 1 : deux colonnes, fleche
SW = "Un support pensé pour l'oral libère l'orateur : l'auditoire regarde, il n'a plus à lire."
s, top = C.content_slide(prs, "I. Le principe : une slide, une idée")
# budget : top 1,72 -> bas du contenu (au-dessus du So What) ; les cartes prennent toute la hauteur
C.add_two_column(s, top, {
    "title": "Ce qu'on évite",
    "bullets": ["Un titre et une liste à puces", "Un document écrit découpé en pages",
                "Un sous-titre écrasé dans le bandeau", "Une donnée sans source"],
}, {
    "title": "Ce qu'on construit",
    "bullets": ["Une forme visuelle par nature d'information", "Un titre court, un complément lisible",
                "Une implication en bas de page", "Une source et son indice de fiabilité"],
}, bottom=C.content_bottom(SW))
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Insister sur la différence entre un document et un support d'exposé.")

# 4 — LAYOUT 1 : variante opposition + phrase punch + etiquette de fleche
SW = "La box n'est pas un résumé : elle dit ce que le fait change pour la décision à venir."
s, top = C.content_slide(prs, "Le « So What ? » : une implication, jamais un rappel")
C.add_two_column(s, top, {
    "title": "Rappel", "title_color": C.MAROON,
    "bullets": ["Reformule ce que la slide vient de montrer", "N'apporte rien à l'auditoire",
                "Se lit comme un sous-titre de plus"],
    "punch": "→ à proscrire",
}, {
    "title": "Implication", "title_color": C.GREEN,
    "bullets": ["Tire la conséquence pour la suite", "Relie le fait au niveau opératif",
                "Prépare la décision ou la question"],
    "punch": "→ la règle",
}, connector="arrow", label="DEVIENT", bottom=C.content_bottom(SW))
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Donner un exemple à l'oral : un fait, puis son implication.")

# 5 — LAYOUT 2a + LAYOUT 5 : chiffres cles et flux
SW = "Vingt minutes ne laissent pas la place à plus de quinze idées : au-delà, on consolide."
s, top = C.content_slide(prs, "II. Les mises en page : chiffrer et enchaîner")
y = C.add_stat_strip(s, top, [("7", "mises en page natives"), ("15", "slides de contenu au plus"),
                              ("20 min", "d'exposé oral"), ("A – D", "indice de fiabilité des sources")])
# budget : rangee de chiffres 1,30 + 0,25 d'air, puis le flux (hauteur calculee sur le texte)
C.add_flow(s, y + 0.25, [
    {"title": "Cadrage", "detail": "Thème, angle, thèse"},
    {"title": "Recherche", "detail": "Sources tracées, indices A à D"},
    {"title": "Plan", "detail": "Une mise en page par slide"},
    {"title": "Production", "detail": "Composants, illustrations, notes"},
    {"title": "Contrôle", "detail": "Audit, images, livraison"},
])
C.add_callout(s, y + 0.25 + 1.0 + 0.25, "Règle de densité",
              ["Si le contenu déborde, on scinde la slide : on ne réduit jamais la taille du texte.",
               "Si la slide reste à moitié vide, on agrandit un bloc ou on ajoute un élément : l'audit signale les deux cas."])
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Les chiffres se voient avant de se lire ; le flux montre l'enchaînement.")

# 6 — LAYOUT 3 : frise en mode carte (moins de 5 evenements) + deux colonnes « vs »
SW = "Trois arrêts seulement : le reste s'enchaîne sans solliciter l'orateur."
s, top = C.content_slide(prs, "Dérouler dans le temps : la frise courte")
y = C.add_timeline(s, top, [
    {"label": "Arrêt 1", "title": "Cadrage", "detail": "Seulement si l'angle est ambigu"},
    {"label": "Arrêt 2", "title": "Plan", "detail": "Tableau des slides à valider"},
    {"label": "Arrêt 3", "title": "Arbitrage", "detail": "Sources contradictoires ou donnée introuvable"},
    {"label": "Fin", "title": "Livraison", "detail": "Fichier et résumé de vigilance"},
])
C.add_two_column(s, y + C.GAP, {"title": "Validé par l'orateur",
                                "bullets": ["L'angle et la thèse", "Le plan", "Les arbitrages de fond"]},
                 {"title": "Traité sans arrêt",
                  "bullets": ["La charte et la mise en page", "Le sourçage et les indices",
                              "Les contrôles avant livraison"]},
                 connector="vs", body_size=11)
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Frise à quatre événements : chaque nœud est encadré pour occuper l'espace.")

# 7 — LAYOUT 3 : frise en mode nu (5 evenements et plus)
SW = "À partir de cinq événements, le volume suffit : les nœuds restent nus sur la ligne."
s, top = C.content_slide(prs, "Dérouler dans le temps : la frise longue")
y = C.add_timeline(s, top + 0.25, [
    {"label": "J-10", "title": "Thème reçu", "detail": "Cadrage"},
    {"label": "J-9", "title": "Recherche", "detail": "Sources et indices"},
    {"label": "J-8", "title": "Plan validé", "detail": "Arrêt 2"},
    {"label": "J-7", "title": "Premier jet", "detail": "Support complet"},
    {"label": "J-3", "title": "Répétition", "detail": "Notes ajustées"},
    {"label": "Jour J", "title": "Exposé", "detail": "20 minutes"},
])
C.add_two_column(s, y + 0.3, {"title": "Moins de cinq dates",
                              "bullets": ["Chaque nœud est encadré dans une mini-carte",
                                          "Trois lignes par carte : repère, fait, détail"]},
                 {"title": "Cinq dates et plus",
                  "bullets": ["Nœuds nus, texte alterné dessus et dessous",
                              "Huit dates au plus sur une même ligne"]},
                 connector="vs", bottom=C.content_bottom(SW))
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Frise à six événements : texte alterné au-dessus et au-dessous.")

# 8 — frise verticale + encadres
SW = "Une série longue se lit mieux de haut en bas, avec la valeur clé en regard de chaque date."
s, top = C.content_slide(prs, "La série datée : frise verticale et encadrés")
bottom = C.content_bottom(SW)
C.add_vertical_timeline(s, top, [
    ("Ét. 1", "Cadrage", "Thème, angle, thèse, durée"),
    ("Ét. 2", "Recherche", "Faits sourcés, indices A à D"),
    ("Ét. 3", "Plan", "Titres, mises en page, illustrations"),
    ("Ét. 4", "Production", "Bibliothèque de composants"),
    ("Ét. 5", "Contrôle", "Audit, rendu en images, relecture"),
    ("Fin", "Livraison", "Fichier et points de vigilance", True),
], width=5.6, bottom=bottom)
y = C.add_callout(s, top, "Le précédent est clair",
                  ["Un premier jet en texte brut ne se rattrape pas par la mise en forme.",
                   "Le montage par composants est la première passe, pas une correction."],
                  left=6.3, width=6.68)
y = C.add_callout(s, y + 0.25, "Pour l'orateur",
                  "Chaque slide porte ses notes : les points de discours y sont rédigés, pas sur le support.",
                  left=6.3, width=6.68)
C.add_callout(s, y + 0.25, "Pour l'auditoire",
              ["Une source par fait, avec son indice de fiabilité.",
               "Aucune note de travail visible sur la diapositive."],
              left=6.3, width=6.68)
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "La dernière ligne peut être mise en alerte (point rouge).")

# 9 — LAYOUT 4 : image + texte, avec une carte hors-ligne
SW = "Une carte réelle se lit d'un coup d'œil ; un pays dessiné à la main ne ressemble à rien."
s, top = C.content_slide(prs, "Situer : la carte hors-ligne")
png = os.path.join(tempfile.mkdtemp(), "carte_demo.png")
carte.render_map(png, bbox=(-11, 40, 22, 56),
                 highlight={"France": carte.GREEN},
                 labels={"France": "FRANCE", "Germany": "Allemagne", "Spain": "Espagne",
                         "Italy": "Italie", "United Kingdom": "Royaume-Uni", "Poland": "Pologne"},
                 markers=[dict(lon=2.35, lat=48.86, label="Paris", color=carte.GOLD)])
C.add_image_text(s, top, png, [
    ("Frontières réelles", "Données Natural Earth embarquées dans le skill : aucun appel réseau au rendu."),
    ("Marqueurs exacts", "Chaque point est posé sur sa longitude et sa latitude, pas à l'estime."),
    ("Lecture immédiate", "Zone d'intérêt en pleine couleur, voisinage estompé."),
], bottom=C.content_bottom(SW), caption="Exemple d'emprise : Europe occidentale")
C.add_sowhat(s, SW)
C.add_source(s, "Natural Earth — frontières 1:50 000 000, domaine public (A)")
C.set_notes(s, "La même mise en page reçoit une photographie ou un schéma.")

# 10 — LAYOUT 6 : tableau
SW = "Le tableau sert à arbitrer : la ligne retenue est surlignée, l'œil y va d'abord."
s, top = C.content_slide(prs, "Arbitrer : le tableau de synthèse")
C.add_table(s, top, ["Nature de l'information", "Mise en page", "Quand la choisir", "Limite"], [
    ["Comparaison, cause et effet", "Deux colonnes", "Deux blocs qui se répondent", "2 blocs"],
    ["Fait chiffré", "Chiffres clés", "Le nombre doit être vu avant d'être lu", "2 à 4"],
    ["Séquence temporelle", "Frise", "L'ordre des faits porte le sens", "8 dates"],
    ["Chaîne logique", "Schéma de flux", "Un processus en étapes", "3 à 5"],
    ["Comparaison multicritère", "Tableau", "Plusieurs options, plusieurs critères", "5 × 6"],
    ["Contraste quantitatif", "Barres", "Avant / après, avec / sans", "4 paires"],
], col_widths=[3.4, 2.3, 4.6, 1.6], highlight=[4], center_cols=[3])
C.add_callout(s, top + 3.05, "Lecture",
              ["Le choix de la mise en page est dicté par la nature de l'information, pas par la commodité.",
               "D'une slide à l'autre, on varie : deux slides voisines ne répètent pas la même forme."])
C.add_sowhat(s, SW)
C.add_source(s, SRC)
C.set_notes(s, "Cinq colonnes et six lignes au plus : au-delà, scinder.")

# 11 — LAYOUT 7 : barres + encadre
SW = "Le contraste se voit à la longueur des barres ; le chiffre exact reste écrit à côté."
s, top = C.content_slide(prs, "Contraster : les barres avant / après")
y = C.add_bars(s, top + 0.05, [
    {"label": "Titre du bandeau", "a": (28, "28 pt dans la charte écrite"), "b": (22, "22 pt dans le support de référence")},
    {"label": "Complément du titre", "a": (32, "32 pt"), "b": (18, "18 pt")},
    {"label": "Corps de texte", "a": (15, "14-15 pt"), "b": (12, "11-12 pt")},
], series=("Charte écrite", "Support de référence"), label_w=2.3)
C.add_callout(s, y + 0.2, "Lecture",
              "Les tailles de cette bibliothèque sont celles du support de référence, relevées dans le fichier.")
C.add_sowhat(s, SW)
C.add_source(s, "IA_EDG-T_v2.pptx — relevé des tailles de police (A)")
C.set_notes(s, "Échelle commune : toutes les barres se comparent entre elles.")

# 12 — LAYOUT 2b : cartes statistiques
SW = "Les cartes bordées regroupent les chiffres quand un autre bloc partage la slide."
s, top = C.content_slide(prs, "Chiffrer : les cartes statistiques")
y = C.add_stat_cards(s, top + 0.1, [("13,33 in", "Largeur de la diapositive"),
                                    ("0,97 in", "Hauteur du bandeau"),
                                    ("12,63 in", "Largeur utile du contenu")], height=1.6)
y = C.add_callout(s, y + 0.3, "Budget vertical",
                  ["Le contenu vit entre le bas du sous-titre et le haut de la box « So What ? ».",
                   "Chaque composant renvoie la cote de son bord inférieur : les blocs se chaînent sans calcul à la main."])
C.add_callout(s, y + 0.25, "Sous-titre long",
              "Un complément de titre sur deux lignes repousse automatiquement le contenu : la cote de départ est recalculée sur le texte réel.")
C.add_sowhat(s, SW)
C.add_source(s, "IA_EDG-T_v2.pptx — relevé des cotes (A)")
C.set_notes(s, "Variante bordée du layout chiffres clés.")

# 13 — synthese : pas de So What (elle en tient lieu)
s, top = C.content_slide(prs, "Synthèse : un support pensé pour l'oral")
y = C.add_two_column(s, top, {"title": "Ce que le support porte", "title_color": C.GREEN,
                              "bullets": ["Une idée par slide", "Un visuel natif, retouchable",
                                          "Une implication, une source"]},
                     {"title": "Ce que l'orateur porte", "title_color": C.MAROON,
                      "bullets": ["Le fil de la démonstration", "Les exemples et les transitions",
                                  "La réponse aux questions"]},
                     connector="both", height=2.8)
C.add_dark_box(s, y + 0.25, "La question ouverte", [
    "Le support ne remplace pas l'exposé : il le rend visible.",
    "Ce qui reste à l'orateur, c'est la thèse — et la façon de la défendre devant un auditoire exigeant.",
    "Trois arrêts au plus pour le préparer : l'angle s'il est ambigu, le plan, les arbitrages de fond.",
    "Tout le reste — charte, sourçage, contrôles — s'applique sans le solliciter.",
])
C.no_sowhat(s)
C.no_source(s)
C.set_notes(s, "La synthèse tient lieu de « So What ? » pour l'ensemble du support.")

# 14 — fin
C.add_closing_slide(prs)

issues = C.audit(prs)
prs.save(OUT)
print("Ecrit :", OUT, "-", len(prs.slides), "diapositives")
