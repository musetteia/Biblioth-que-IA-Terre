# -*- coding: utf-8 -*-
"""Pièces jointes PNG et fonds de carte TopoJSON (skills et projets).
Lancer :  python3 -I outils-validation/tests/test_images_cartes.py"""
import json, os, struct, sys, zlib
from pathlib import Path

RACINE = Path(os.path.dirname(os.path.abspath(__file__))).parent.parent
sys.path.insert(0, str(RACINE / "outils-validation" / "valider-depot" / "scripts"))
sys.path.insert(0, str(RACINE / "outils"))
import analyse_pj  # noqa: E402

ECHECS = []


def verifier(nom, cond, detail=""):
    print(("  ok   " if cond else "  ECHEC ") + nom + ((" -> " + str(detail)[:400]) if (detail and not cond) else ""))
    if not cond:
        ECHECS.append(nom)


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


def png(extra=b""):
    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    idat = zlib.compress(b"\x00\xff\x00\x00")
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + extra + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def analyser(nom, octets):
    return analyse_pj.analyser_fichier(nom, octets)


r = analyser("logo.png", png())
verifier("PNG valide accepté", not r["refus"] and r["type"] == "png", r)
verifier("PNG valide : octets identiques", r["octets"] == png())

meta = chunk(b"tEXt", b"Author\x00Jean Dupont") + chunk(b"eXIf", b"MM\x00*")
r = analyser("logo.png", png(meta))
verifier("PNG avec métadonnées : acceptées, métadonnées retirées", not r["refus"] and r["octets"] == png() and r["alertes"], r)

r = analyser("logo.png", b"GIF89a" + b"\x00" * 40)
verifier("faux PNG refusé", bool(r["refus"]), r)

r = analyser("logo.png", png()[:-8])
verifier("PNG tronqué refusé", bool(r["refus"]), r)

corrompu = bytearray(png()); corrompu[20] ^= 0xFF
r = analyser("logo.png", bytes(corrompu))
verifier("PNG corrompu (CRC) refusé", bool(r["refus"]), r)

r = analyser("logo.png", png() + b"MZ-donnees-cachees")
verifier("données après la fin du PNG refusées", bool(r["refus"]), r)

r = analyser("logo.png", png(chunk(b"IDAT", b"") * 0) + b"")
verifier("PNG simple toujours accepté", not r["refus"], r)

topo = json.dumps({"type": "Topology", "arcs": [[[0, 0], [1, 1]]], "objects": {"pays": {"type": "GeometryCollection", "geometries": []}}}).encode()
r = analyser("carte.topojson", topo)
verifier("TopoJSON valide accepté", not r["refus"] and r["type"] == "topojson", r)

r = analyser("carte.topojson", b"{pas du json")
verifier("TopoJSON illisible refusé", bool(r["refus"]), r)

r = analyser("carte.topojson", json.dumps({"type": "FeatureCollection", "features": []}).encode())
verifier("JSON qui n'est pas une Topology refusé", bool(r["refus"]), r)

topo_mail = json.dumps({"type": "Topology", "arcs": [], "objects": {"x": {"nom": "contact: jean.dupont@orange.fr"}}}).encode()
r = analyser("carte.topojson", topo_mail)
verifier("TopoJSON contenant un courriel refusé", bool(r["refus"]), r)

r = analyser("carte.topojson", b" " * 1_100_000)
verifier("TopoJSON trop lourd refusé", bool(r["refus"]), r)

r = analyse_pj.analyser_fichier("logo.png", png(), application=True)
verifier("PNG seul refusé pour une application", bool(r["refus"]), r)

if ECHECS:
    print("\n%d échec(s) : %s" % (len(ECHECS), ", ".join(ECHECS)))
    sys.exit(1)
print("\nTous les tests passent.")
