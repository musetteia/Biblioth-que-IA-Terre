#!/usr/bin/env python3
"""Comptages du RETEX d'un module à partir de l'onglet « Réponses » (questionnaires validés).

Usage : python3 stats_reponses.py reponses.csv --module 07 [--effectif 16] [--seuil 80]
        (accepte aussi un .xlsx : l'onglet « Réponses » est lu)
Sortie : JSON sur la sortie standard. Aucun nom de personne n'y figure.

Règles : pourcentages sur les avis exprimés, hors « Non suivi ». Lecture : « base faible » sous 6 avis ;
« avis partagés » si au moins un tiers de favorables et un tiers de défavorables ; « majorité défavorable »
au-delà de 50 % de défavorables ; sinon « favorable ». Les textes vides de sens (RAS, néant…) sont écartés.
"""
import argparse
import csv
import json
import math
import re
import sys

COLONNES = ["Module", "ID membre", "Nom", "Prénom", "Réf", "Date", "Activité", "Appréciation", "Points positifs",
            "Points perfectibles", "Conclusions / propositions", "Validé le"]
AVIS = ["Très utile", "Utile", "Peu utile", "Sans valeur ajoutée", "Non suivi"]
VIDE = re.compile(r"^\s*(ras|r\.a\.s\.?|néant|neant|rien|rien à signaler|aucun|aucune|n/a|-|\.)\s*$", re.I)


def id_module(v):
    s = str(v if v is not None else "").strip()
    if re.fullmatch(r"\d+\.0", s):
        s = s[:-2]
    return "0" + s if re.fullmatch(r"\d", s) else s


def lire(chemin):
    if chemin.lower().endswith(".xlsx"):
        import openpyxl
        wb = openpyxl.load_workbook(chemin, read_only=True, data_only=True)
        if "Réponses" not in wb.sheetnames:
            sys.exit("Onglet « Réponses » absent du classeur.")
        lignes = [["" if c is None else str(c) for c in r] for r in wb["Réponses"].iter_rows(values_only=True)]
    else:
        with open(chemin, encoding="utf-8-sig", newline="") as f:
            lignes = list(csv.reader(f))
    if not lignes or [c.strip() for c in lignes[0][:len(COLONNES)]] != COLONNES:
        sys.exit("En-têtes inattendus : le fichier doit être l'onglet « Réponses » du classeur RETEX.\nAttendu : %s" % COLONNES)
    return [dict(zip(COLONNES, (l + [""] * len(COLONNES))[:len(COLONNES)])) for l in lignes[1:] if any(c.strip() for c in l)]


def lecture(n, fav, neg):
    if n == 0:
        return "aucun avis"
    if n < 6:
        return "base faible"
    if min(fav, neg) / n >= 1 / 3:
        return "avis partagés"
    if neg / n > 0.5:
        return "majorité défavorable"
    return "favorable"


def pct(x, y):
    return round(x / y * 100) if y else None


def textes(lignes, cle):
    return [l[cle].strip() for l in lignes if l[cle].strip() and not VIDE.match(l[cle])]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fichier")
    p.add_argument("--module", required=True)
    p.add_argument("--effectif", type=int)
    p.add_argument("--seuil", type=float, default=80)
    a = p.parse_args()
    mod = id_module(a.module)
    lignes = [l for l in lire(a.fichier) if id_module(l["Module"]) == mod]
    if not lignes:
        sys.exit("Aucune réponse validée pour le module %s." % mod)
    membres = sorted({l["ID membre"].strip() for l in lignes})
    alertes = []
    refs = []
    for l in lignes:
        if l["Réf"].strip() not in refs:
            refs.append(l["Réf"].strip())
    activites = []
    bilan = None
    for ref in refs:
        ls = [l for l in lignes if l["Réf"].strip() == ref]
        par_membre = {}
        for l in ls:
            par_membre[l["ID membre"].strip()] = par_membre.get(l["ID membre"].strip(), 0) + 1
        if any(v > 1 for v in par_membre.values()):
            alertes.append("%s : un même membre figure plusieurs fois" % ref)
        if len(par_membre) != len(membres):
            alertes.append("%s : %d réponse(s) pour %d répondant(s)" % (ref, len(par_membre), len(membres)))
        bloc = {"ref": ref, "date": ls[0]["Date"].strip(), "activite": ls[0]["Activité"].strip(),
                "points_positifs": textes(ls, "Points positifs"), "points_perfectibles": textes(ls, "Points perfectibles"),
                "conclusions_propositions": textes(ls, "Conclusions / propositions")}
        if ref == "BILAN":
            bilan = bloc
            continue
        c = {k: sum(1 for l in ls if l["Appréciation"].strip() == k) for k in AVIS}
        inconnus = sorted({l["Appréciation"].strip() for l in ls if l["Appréciation"].strip() and l["Appréciation"].strip() not in AVIS})
        if inconnus:
            alertes.append("%s : appréciation(s) hors liste %s" % (ref, inconnus))
        sans_reponse = sum(1 for l in ls if not l["Appréciation"].strip())
        hors_liste = sum(1 for l in ls if l["Appréciation"].strip() in inconnus)
        n = c["Très utile"] + c["Utile"] + c["Peu utile"] + c["Sans valeur ajoutée"]
        fav, neg = c["Très utile"] + c["Utile"], c["Peu utile"] + c["Sans valeur ajoutée"]
        sans_appreciation = sans_reponse == len(ls)
        bloc.update({
            "sans_appreciation": sans_appreciation, "comptes": c, "sans_reponse": sans_reponse, "avis_exprimes": n,
            "pct_favorables": pct(fav, n), "pct_defavorables": pct(neg, n), "pct_tres_utile": pct(c["Très utile"], n),
            "lecture": None if sans_appreciation else lecture(n, fav, neg),
            "reconciliation_ok": n + c["Non suivi"] + sans_reponse + hors_liste == len(ls),
        })
        activites.append(bloc)
    sortie = {"module": mod, "repondants": len(membres), "alertes": alertes, "activites": activites, "bilan": bilan}
    if a.effectif:
        requis = math.ceil(a.seuil / 100 * a.effectif - 1e-9)
        sortie.update({"effectif": a.effectif, "taux_reponse_pct": pct(len(membres), a.effectif),
                       "validations_requises": requis, "seuil_atteint": len(membres) >= requis})
    json.dump(sortie, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
