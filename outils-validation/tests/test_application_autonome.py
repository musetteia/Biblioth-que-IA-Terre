# -*- coding: utf-8 -*-
"""Application autonome (capacité « aucune ») et identifiants d'espaces de noms XML tolérés dans le code d'une application.
Lancer :  python3 outils-validation/tests/test_application_autonome.py"""
import os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, os.path.join(RACINE, "outils-validation", "valider-depot", "scripts"))
sys.path.insert(0, os.path.join(RACINE, "outils"))
import analyse_pj, valider_depot, commun   # noqa: E402

ECHECS = []


def verifier(nom, cond, detail=""):
    print(("  ok   " if cond else "  ECHEC ") + nom + ((" -> " + str(detail)[:400]) if (detail and not cond) else ""))
    if not cond:
        ECHECS.append(nom)


def code(js):
    res = {"refus": [], "alertes": []}
    analyse_pj._analyser_code_application(js, "le code", res)
    return res


# --- identifiants d'espaces de noms XML -------------------------------------------------------------------------
NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
r = code('const x = `<w:document xmlns:w="%s"><w:body/></w:document>`;' % NS)
verifier("identifiant Word entre guillemets : toléré", not r["refus"], r)
verifier("… et signalé au validateur", any("espaces de noms" in a for a in r["alertes"]), r)
r = code("const a = 'xmlns:dc=\\\"http://purl.org/dc/elements/1.1/\\\"';")
verifier("identifiant suivi d'un guillemet échappé : toléré", not r["refus"], r)
r = code("\n".join('const n%d = "%s";' % (i, u) for i, u in enumerate(analyse_pj.ESPACES_DE_NOMS_XML)))
verifier("toute la liste fermée est tolérée", not r["refus"], r)
for nom, js in [
    ("autre adresse", 'const u = "https://exemple-collecte.fr/api";'),
    ("identifiant prolongé par un chemin", 'const u = "%s/../../collecte";' % NS),
    ("identifiant prolongé par une requête", 'const u = "%s?x=1";' % NS),
    ("même site, autre chemin", 'const u = "http://schemas.openxmlformats.org/autre";'),
    ("identifiant hors guillemets (commentaire)", "const a = 1;\n// %s\nconst b = 2;" % NS),
    ("identifiant en https", 'const u = "%s";' % NS.replace("http://", "https://")),
    ("adresse sans protocole", 'const u = "//cdn.exemple.fr/x.js";'),
]:
    r = code(js)
    verifier("toujours refusé : " + nom, any("adresse distante" in x for x in r["refus"]), r)
r = code('const a = "%s";\n\nconst b = "https://exemple.fr";' % NS)
verifier("le numéro de ligne du refus reste exact", any("(ligne 3)" in x for x in r["refus"]), r)
r = code('fetch("%s");' % NS)
verifier("un fetch reste signalé même vers un identifiant toléré", any("fetch" in a for a in r["alertes"]), r)

# --- application autonome ---------------------------------------------------------------------------------------
BASE = ["aucune-donnee-reelle", "exemples-fictifs", "aucun-nom-adresse"]


def app(capacites, quatrieme, detectees=()):
    propre = {"type": "application", "ia_compatibles": ["claude"], "capacites": capacites, "controles": BASE + [quatrieme]}
    return valider_depot.verifier_application(propre, {"capacites_detectees": list(detectees)})


verifier("autonome : [aucune] + aucun-appel-reseau accepté", app(["aucune"], "aucun-appel-reseau") == [], app(["aucune"], "aucun-appel-reseau"))
verifier("autonome : seul-appel-claude refusé", app(["aucune"], "seul-appel-claude") != [])
verifier("autonome : services-declares refusé", app(["aucune"], "services-declares") != [])
verifier("« aucune » combinée à une autre capacité : refusé", app(["aucune", "db"], "seul-appel-claude") != [] and app(["aucune", "sample"], "aucun-appel-reseau") != [])
verifier("autonome dont le code appelle Claude : refusé", any("sample" in p for p in app(["aucune"], "aucun-appel-reseau", ["sample"])))
verifier("autonome dont le code utilise la base de Claude : refusé", any("db" in p for p in app(["aucune"], "aucun-appel-reseau", ["db"])))
verifier("inchangé : [sample] + seul-appel-claude accepté", app(["sample"], "seul-appel-claude", ["sample"]) == [])
verifier("inchangé : [db] + aucun-appel-reseau refusé", app(["db"], "aucun-appel-reseau") != [])
verifier("inchangé : capacités vides refusées", app([], "aucun-appel-reseau") != [])
verifier("engagements requis (validateur) : autonome = les quatre d'origine", tuple(valider_depot.controles_requis("application", ["aucune"])) == tuple(valider_depot.CONTROLES_REQUIS))
verifier("engagements requis (validateur) : [db] inchangé", "seul-appel-claude" in valider_depot.controles_requis("application", ["db"]))
verifier("engagements requis (site) : mêmes règles", commun.controles_requis("application", ["aucune"]) == commun.CONTROLES_BASE and "seul-appel-claude" in commun.controles_requis("application", ["sample"]))
verifier("« aucune » est dans les deux vocabulaires", "aucune" in valider_depot.VOCAB["capacites"] and "aucune" in commun.charger_json(os.path.join(RACINE, "vocabulaires.json"))["capacites"] if hasattr(commun, "charger_json") else "aucune" in valider_depot.VOCAB["capacites"])

print("\nTous les tests passent." if not ECHECS else "\n%d ECHEC(S) : %s" % (len(ECHECS), ECHECS))
sys.exit(1 if ECHECS else 0)
