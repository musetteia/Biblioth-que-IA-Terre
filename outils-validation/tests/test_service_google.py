# -*- coding: utf-8 -*-
"""Applications avec service Google déclaré (Apps Script propre à chaque installation) : analyse, skill, robot, de bout en bout.
Lancer :  python3 -I outils-validation/tests/test_service_google.py"""
import base64, hashlib, io, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = Path(ICI).parent.parent
SCRIPTS = RACINE / "outils-validation" / "valider-depot" / "scripts"
SCRIPT = SCRIPTS / "valider_depot.py"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(RACINE / "outils"))
import analyse_pj  # noqa: E402

ECHECS = []


def verifier(nom, cond, detail=""):
    print(("  ok   " if cond else "  ECHEC ") + nom + ((" -> " + str(detail)[:500]) if (detail and not cond) else ""))
    if not cond:
        ECHECS.append(nom)


def fabriquer_zip(fichiers):
    sortie = io.BytesIO()
    with zipfile.ZipFile(sortie, "w", zipfile.ZIP_DEFLATED) as z:
        for nom, contenu in fichiers.items():
            z.writestr(nom, contenu)
    return sortie.getvalue()


INDEX = ('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Inventaire</title></head><body><div id="x">Bonjour</div>'
         '<script src="app.js"></script></body></html>')
APP_JS = ("const URL_SERVICE = '';\n"
          "function envoyer(isbn) { return fetch(URL_SERVICE + '?isbn=' + encodeURIComponent(isbn)).then(r => r.json()); }\n")
CODE_GS = ("function doGet(e) {\n"
           "  var r = UrlFetchApp.fetch('https://catalogue.bnf.fr/api/SRU?query=' + e.parameter.isbn);\n"
           "  var f = DriveApp.getRootFolder().createFolder('Photos');\n"
           "  var s = SpreadsheetApp.create('Inventaire');\n"
           "  return ContentService.createTextOutput(r.getContentText());\n}\n")
SAIN = {"index.html": INDEX, "app.js": APP_JS, "Code.gs.txt": CODE_GS}
SERVICE = {"domaines": ["catalogue.bnf.fr", "googleapis.com"], "autorisations": ["drive", "sheets", "urlfetch"]}


def analyser(fichiers, service=SERVICE):
    return analyse_pj.analyser_fichier("app.zip", fabriquer_zip(fichiers), application=True, service=service)


def refuse(nom, fichiers, mot, service=SERVICE):
    r = analyser(fichiers, service)
    verifier(nom, bool(r["refus"]) and any(mot.lower() in x.lower() for x in r["refus"]), r["refus"] or "(aucun refus)")


print("Analyse de l'archive")
r = analyser(SAIN)
verifier("archive saine avec service déclaré : acceptée", not r["refus"], r["refus"])
verifier("autorisations détectées : drive, sheets, urlfetch", r.get("autorisations_detectees") == ["drive", "sheets", "urlfetch"], r.get("autorisations_detectees"))
verifier("fichier .gs.txt reconnu", r.get("fichiers_gs") == ["Code.gs.txt"], r.get("fichiers_gs"))
verifier("fetch() de la page : simple alerte pour le validateur", any("fetch" in x for x in r["alertes"]), r["alertes"])
verifier("UrlFetchApp : alerte pour le validateur", any("UrlFetchApp" in x for x in r["alertes"]), r["alertes"])
r2 = analyser(dict(SAIN, **{"Code.gs": CODE_GS}) | {"Code.gs.txt": None} if False else {"index.html": INDEX, "app.js": APP_JS, "Code.gs": CODE_GS})
verifier("fichier .gs accepté lorsque le service est déclaré", not r2["refus"], r2["refus"])
refuse("sans déclaration, un .gs est refusé", SAIN, "service google", service=None)
refuse("site non déclaré dans le code .gs : refusé", dict(SAIN, **{"Code.gs.txt": CODE_GS + "UrlFetchApp.fetch('https://exemple-pirate.org/x');"}), "exemple-pirate.org")
verifier("sous-domaine d'un site déclaré : accepté", not analyser(dict(SAIN, **{"Code.gs.txt": CODE_GS + "UrlFetchApp.fetch('https://www.googleapis.com/books/v1');"}))["refus"])
refuse("adresse distante dans la page : toujours refusée", dict(SAIN, **{"app.js": APP_JS + "const z = 'https://unpkg.com/zxing.js';"}), "adresse distante")
refuse("messagerie : refusée", dict(SAIN, **{"Code.gs.txt": CODE_GS + "GmailApp.sendEmail('a','b','c');"}), "messagerie")
refuse("identifiant réel de dossier : refusé", dict(SAIN, **{"Code.gs.txt": CODE_GS + "DriveApp.getFolderById('1AbCdEfGhIjKlMnOpQrStUvWxYz012345');"}), "identifiant réel")
refuse("eval dans le .gs : refusé", dict(SAIN, **{"Code.gs.txt": CODE_GS + "eval('1');"}), "évaluation")
refuse("clé apparente dans le .gs : refusée", dict(SAIN, **{"Code.gs.txt": CODE_GS + "var apiKey = 'abcd1234efgh5678ijkl';"}), "clé")

print("Dépôt : skill, robot, fiche")


def pj(nom, octets):
    return {"nom": nom, "taille": len(octets), "sha256": hashlib.sha256(octets).hexdigest(), "contenu_b64": base64.b64encode(octets).decode()}


def depot(octets, **changes):
    d = {"format": "bibliotheque-ia-terre/proposition", "titre": "Inventaire bibliothèque", "resume": "Scanner des livres au smartphone.", "type": "application",
         "usage": "code-scripts", "niveau": "debutant", "langue": "fr", "auteur": "Pseudo",
         "probleme": "Inventorier.", "donne": "Rien.", "recoit": "Une page.",
         "etapes": [{"titre": "Ouvrir", "entree": "archive", "sortie": "page", "qui": "vous"}, {"titre": "Scanner", "entree": "page", "sortie": "ligne", "qui": "vous"}],
         "ia_compatibles": ["claude"], "capacites": ["service-google"], "domaines_declares": ["catalogue.bnf.fr", "googleapis.com"],
         "autorisations_google": ["drive", "sheets", "urlfetch"],
         "controles": ["aucune-donnee-reelle", "exemples-fictifs", "aucun-nom-adresse", "services-declares"],
         "contenu": "# Inventaire\n\nCe que fait l'application, et comment s'en servir.\n",
         "pieces_jointes": [pj("inventaire.zip", octets)], "reception": {"adresse": "x@intradef.gouv.fr"}}
    d.update(changes)
    return d


def lancer(*args):
    return subprocess.run([sys.executable, "-I", str(SCRIPT)] + [str(a) for a in args], capture_output=True, text=True, encoding="utf-8")


def ecrire(dossier, nom, obj):
    c = os.path.join(dossier, nom)
    open(c, "w", encoding="utf-8").write(json.dumps(obj, ensure_ascii=False))
    return c


b = fabriquer_zip(SAIN)
with tempfile.TemporaryDirectory() as tmp:
    c = ecrire(tmp, "ok.json", depot(b))
    a = json.loads(lancer("analyser", c).stdout)
    verifier("analyser : aucun problème bloquant", not a["problemes_bloquants"], a["problemes_bloquants"])
    compl = ecrire(tmp, "compl.json", {})
    r = lancer("finaliser", c, compl, "--validateur", "Val", "--sortie", tmp)
    verifier("finaliser réussit", r.returncode == 0, r.stdout + r.stderr)
    valide = os.path.join(tmp, "valide-inventaire-bibliotheque.json")
    v = json.load(open(valide, encoding="utf-8"))
    verifier("le fichier validé garde capacités, sites et services", v["capacites"] == ["service-google"] and v["domaines_declares"] == ["catalogue.bnf.fr", "googleapis.com"]
             and v["autorisations_google"] == ["drive", "sheets", "urlfetch"], {k: v.get(k) for k in ("capacites", "domaines_declares", "autorisations_google")})
    verifier("la fiche de validation mentionne le service Google et la relecture des .gs", "Service Google déclaré" in r.stdout and "fichiers .gs" in r.stdout, r.stdout[-600:])

    import integrer_validations as iv, importer, commun  # noqa: E402
    projets = Path(tmp) / "projets"
    projets.mkdir()
    iv.PROJETS = projets
    vocab = commun.charger_vocabulaires()
    try:
        ident, d = iv.integrer(Path(valide), vocab, set())
        fiche = (projets / ident / "README.md").read_text(encoding="utf-8")
        verifier("la fiche déclare service-google, sites et services", "capacites: [service-google]" in fiche and "domaines_declares: [catalogue.bnf.fr, googleapis.com]" in fiche
                 and "autorisations_google: [drive, sheets, urlfetch]" in fiche, fiche[:700])
        verifier("la fiche porte « services-declares » et ni « seul-appel-claude » ni « aucun-appel-reseau »", "services-declares" in fiche and "seul-appel-claude" not in fiche and "aucun-appel-reseau" not in fiche)
        inst = (projets / ident / "installation.md").read_text(encoding="utf-8")
        verifier("l'installation explique le déploiement Apps Script", "script.google.com" in inst and "Nouveau déploiement" in inst and "Google Drive" in inst, inst)
        rapport = importer.verifier(projets / ident, ident, set(), vocab)
        verifier("le projet fabriqué passe toutes les vérifications (robot)", not rapport.erreurs, rapport.erreurs)
    except importer.ErreurProposition as e:
        verifier("le robot fabrique le projet", False, e)

    print("Dépôts incohérents")
    sans_gs = fabriquer_zip({"index.html": INDEX, "app.js": APP_JS})
    for libelle, changes in [
        ("service utilisé mais autorisation non déclarée", {"autorisations_google": ["drive", "urlfetch"]}),
        ("site invalide (avec http://)", {"domaines_declares": ["https://catalogue.bnf.fr/x"]}),
        ("engagement « seul-appel-claude » avec un service Google", {"controles": ["aucune-donnee-reelle", "exemples-fictifs", "aucun-nom-adresse", "seul-appel-claude"]}),
        ("engagement « services-declares » manquant", {"controles": ["aucune-donnee-reelle", "exemples-fictifs", "aucun-nom-adresse"]}),
        ("autorisation inconnue", {"autorisations_google": ["drive", "sheets", "urlfetch", "gmail"]}),
        ("urlfetch déclaré sans aucun site", {"domaines_declares": []}),
        ("sites déclarés sans service-google", {"capacites": ["sample"]}),
    ]:
        c1 = ecrire(tmp, "i.json", depot(b, **changes))
        a = json.loads(lancer("analyser", c1).stdout)
        r = lancer("finaliser", c1, compl, "--validateur", "Val", "--sortie", os.path.join(tmp, "z"))
        verifier(libelle + " : refusé", bool(a["problemes_bloquants"]) and r.returncode == 1, a["problemes_bloquants"] or r.stdout)
    b2 = fabriquer_zip(dict(SAIN, **{"Code.gs.txt": CODE_GS + "UrlFetchApp.fetch('https://www.googleapis.com/books/v1');"}))
    c2 = ecrire(tmp, "b2.json", depot(b2, domaines_declares=["catalogue.bnf.fr"]))
    r = lancer("finaliser", c2, compl, "--validateur", "Val", "--sortie", os.path.join(tmp, "z"))
    verifier("site cité dans le code mais non déclaré : refusé", r.returncode == 1 and "googleapis" in r.stdout, r.stdout)
    r = lancer("finaliser", ecrire(tmp, "g.json", depot(b)), compl, "--validateur", "Val", "--sortie", os.path.join(tmp, "z2"))
    verifier("contrôle de référence : le dépôt sain passe encore", r.returncode == 0, r.stdout)
    # Sans service déclaré, un .gs dans le zip d'une application ordinaire est refusé par le skill
    ordinaire = depot(b, capacites=["sample"], domaines_declares=[], autorisations_google=[],
                      controles=["aucune-donnee-reelle", "exemples-fictifs", "aucun-nom-adresse", "seul-appel-claude"])
    ordinaire.pop("domaines_declares"); ordinaire.pop("autorisations_google")
    r = lancer("finaliser", ecrire(tmp, "o.json", ordinaire), compl, "--validateur", "Val", "--sortie", os.path.join(tmp, "z3"))
    verifier("application ordinaire contenant un .gs : refusée", r.returncode == 1 and "Apps Script" in r.stdout, r.stdout)

print("\n" + (str(len(ECHECS)) + " ECHEC(S) : " + ", ".join(ECHECS) if ECHECS else "Tous les tests passent."))
sys.exit(1 if ECHECS else 0)
