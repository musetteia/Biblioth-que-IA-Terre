#!/usr/bin/env python3
"""Contrôle le bloc d'un module avant de le remettre au rédacteur.

Usage : python3 controle_module.py bloc.json
Sortie : anomalies (bloquantes), avertissements (à relire), résumé. Code de retour 1 s'il reste une anomalie.
"""
import json
import re
import sys
from datetime import datetime


def controler(bloc):
    err, avert = [], []
    mod = bloc.get("module") or {}
    ident = str(mod.get("id", "")).strip()
    if not ident:
        err.append("module.id absent")
    if not str(mod.get("intitule", "")).strip():
        err.append("module.intitule absent")
    acts = bloc.get("activites")
    if not isinstance(acts, list) or not acts:
        err.append("aucune activité")
        return err, avert, []
    refs, couples, fins = set(), set(), []
    for i, a in enumerate(acts, 1):
        lib = "activité %d (%s)" % (i, a.get("ref", "?"))
        inconnus = set(a) - {"ref", "phase", "date", "intitule", "note", "sans_appreciation", "fin"}
        if inconnus:
            err.append("%s : champ(s) inconnu(s) %s" % (lib, sorted(inconnus)))
        ref = str(a.get("ref", "")).strip()
        if not ref:
            err.append(lib + " : ref absente")
        elif ref == "BILAN":
            err.append(lib + " : ref « BILAN » réservée")
        elif ref in refs:
            err.append(lib + " : ref en double")
        elif not re.fullmatch(r"M\d{2}-A\d{2}", ref):
            avert.append(lib + " : ref hors du format conseillé MNN-ANN")
        refs.add(ref)
        titre = str(a.get("intitule", "")).strip()
        if not titre:
            err.append(lib + " : intitule absent")
        date = str(a.get("date", "")).strip()
        if not re.fullmatch(r"\d{2}/\d{2}", date):
            err.append(lib + " : date attendue au format JJ/MM, reçu « %s »" % date)
        if (date, titre) in couples:
            err.append(lib + " : même date et même intitulé qu'une autre activité")
        couples.add((date, titre))
        if "sans_appreciation" in a and not isinstance(a["sans_appreciation"], bool):
            err.append(lib + " : sans_appreciation doit valoir true ou false")
        fin = str(a.get("fin", "")).strip()
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", fin):
                raise ValueError
            d = datetime.strptime(fin, "%Y-%m-%d %H:%M")
        except ValueError:
            err.append(lib + " : fin attendue au format AAAA-MM-JJ HH:MM (date réelle), reçu « %s »" % fin)
            continue
        if re.fullmatch(r"\d{2}/\d{2}", date) and d.strftime("%d/%m") != date:
            avert.append("%s : la date affichée (%s) diffère du jour de fin (%s)" % (lib, date, d.strftime("%d/%m")))
        if fins and d < fins[-1]:
            avert.append(lib + " : heure de fin antérieure à celle de l'activité précédente (ordre d'affichage = ordre du bloc)")
        fins.append(d)
    return err, avert, fins


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        bloc = json.load(f)
    err, avert, fins = controler(bloc)
    for e in err:
        print("ANOMALIE      " + e)
    for a in avert:
        print("AVERTISSEMENT " + a)
    n = len(bloc.get("activites") or [])
    if fins:
        print("Résumé : %d activité(s) ; première ouverture %s ; questionnaire complet %s." % (
            n, min(fins).strftime("%d/%m %H:%M"), max(fins).strftime("%d/%m %H:%M")))
    print("Bloc conforme." if not err else "%d anomalie(s) : corriger avant de remettre le bloc." % len(err))
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
