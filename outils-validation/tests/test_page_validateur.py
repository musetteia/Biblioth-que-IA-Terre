# -*- coding: utf-8 -*-
"""Page « Valider un dépôt » du site : le skill valider-depot y est téléchargeable, identique à son dossier, avec ses dates.
Travaille dans une copie du dépôt. Lancer :  python3 outils-validation/tests/test_page_validateur.py"""
import os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

RACINE = Path(os.path.dirname(os.path.abspath(__file__))).parent.parent
ECHECS = []


def verifier(nom, cond, detail=""):
    print(("  ok   " if cond else "  ECHEC ") + nom + ((" -> " + str(detail)[:400]) if (detail and not cond) else ""))
    if not cond:
        ECHECS.append(nom)


tmp = tempfile.mkdtemp()
copie = Path(tmp) / "depot"
shutil.copytree(str(RACINE), str(copie), ignore=shutil.ignore_patterns("site", "__pycache__", "node_modules"))
r = subprocess.run([sys.executable, "outils/build.py"], cwd=str(copie), capture_output=True, text=True)
verifier("le site se fabrique", r.returncode == 0, r.stderr)

page = copie / "site" / "pages" / "valider.html"
verifier("la page valider.html existe", page.is_file())
html = page.read_text(encoding="utf-8") if page.is_file() else ""
verifier("bouton de téléchargement du skill", 'href="../telechargements/valider-depot.zip" download' in html)
verifier("la notice du validateur est reprise", "Installer le skill" in html and "Déposer le résultat" in html)
verifier("aucun lien de téléchargement vers GitHub dans la page", "raw/main/outils-validation/valider-depot.zip" not in html)
git = (RACINE / ".git").exists()
verifier("dates affichées (site et skill)" if git else "sans Git : pas de date inventée",
         ("Dernière mise à jour du site" in html and "Dernière modification du skill" in html) if git else "Dernière mise à jour du site" not in html)

archive = copie / "site" / "telechargements" / "valider-depot.zip"
verifier("l'archive du skill est publiée", archive.is_file())
if archive.is_file():
    source = copie / "outils-validation" / "valider-depot"
    attendus = {"valider-depot/" + f.relative_to(source).as_posix(): f.read_bytes()
                for f in source.rglob("*") if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc"}
    with zipfile.ZipFile(str(archive)) as z:
        contenu = {n: z.read(n) for n in z.namelist()}
    verifier("l'archive est identique au dossier du skill", contenu == attendus, sorted(set(contenu) ^ set(attendus)))
    verifier("SKILL.md à la racine du dossier valider-depot", "valider-depot/SKILL.md" in contenu)
    depot = RACINE / "outils-validation" / "valider-depot.zip"
    with zipfile.ZipFile(str(depot)) as z:
        verifier("valider-depot.zip du dépôt à jour lui aussi (sinon : python outils-validation/fabriquer_zip.py)",
                 {n: z.read(n) for n in z.namelist() if not n.endswith("/")} == attendus)

contribuer = (copie / "site" / "pages" / "contribuer.html").read_text(encoding="utf-8")
verifier("la page Contribuer renvoie vers la page des validateurs", 'href="valider.html"' in contribuer)
shutil.rmtree(tmp, ignore_errors=True)
print("\nTous les tests passent." if not ECHECS else "\n%d ECHEC(S) : %s" % (len(ECHECS), ECHECS))
sys.exit(1 if ECHECS else 0)
