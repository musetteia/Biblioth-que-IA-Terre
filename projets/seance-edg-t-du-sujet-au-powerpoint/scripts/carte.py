# -*- coding: utf-8 -*-
"""
Cartes geographiques hors-ligne pour les supports EDG-T.

Frontieres reelles (Natural Earth, domaine public, via le paquet world-atlas 50m embarque
dans assets/monde_50m.topojson). Aucun appel reseau : rien ne sort de la machine.

Projection equirectangulaire (x = longitude, y = latitude). La hauteur de la figure est
calculee a partir de la largeur avec le facteur cos(latitude moyenne) ; on n'appelle JAMAIS
ax.set_aspect(), donc l'axe remplit exactement le canevas et la position d'un point se
calcule par une regle de trois (voir lonlat_to_fraction).

Exemple :
    import carte
    carte.render_map("carte.png", bbox=(18, 43, 42, 56),
                     highlight={"Ukraine": carte.GREEN, "Russia": carte.MAROON},
                     labels={"Ukraine": "UKRAINE", "Russia": "RUSSIE", "Poland": "Pologne"},
                     markers=[dict(lon=30.52, lat=50.45, label="Kiev"),
                              dict(lon=36.23, lat=49.99, label="Kharkiv", color=carte.MAROON)])

Les noms de pays sont ceux de Natural Earth, en anglais : lister avec  python carte.py --pays ukr
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOPO = os.path.join(os.path.dirname(HERE), "assets", "monde_50m.topojson")

GREEN, NAVY, MAROON, GREY, GOLD = "#375623", "#122238", "#8A2B2B", "#5A6B7A", "#B8860B"
BASE = "#9AA5B1"

_cache = {}


def _load():
    if "countries" in _cache:
        return _cache["countries"]
    with open(TOPO, encoding="utf-8") as fh:
        topo = json.load(fh)
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(indices):
        out = []
        for i in indices:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out

    countries = {}
    for g in topo["objects"]["countries"]["geometries"]:
        name = (g.get("properties") or {}).get("name") or str(g.get("id"))
        polys = [g["arcs"]] if g["type"] == "Polygon" else g.get("arcs", [])
        rings = []
        for poly in polys:
            for k, r in enumerate(poly):
                pts = ring(r)
                lons = [p[0] for p in pts]
                if max(lons) - min(lons) > 180:        # artefact d'antimeridien (Russie, Fidji)
                    continue
                rings.append((k == 0, pts))
        countries.setdefault(name, []).extend(rings)
    _cache["countries"] = countries
    return countries


def country_names(filter_=None):
    names = sorted(_load().keys())
    if filter_:
        names = [n for n in names if filter_.lower() in n.lower()]
    return names


def figure_size(bbox, width_px=1800):
    """(largeur, hauteur) en pixels pour une emprise (lon_min, lat_min, lon_max, lat_max)."""
    lon0, lat0, lon1, lat1 = bbox
    k = math.cos(math.radians((lat0 + lat1) / 2.0))
    return width_px, int(round(width_px * (lat1 - lat0) / ((lon1 - lon0) * k)))


def lonlat_to_fraction(lon, lat, bbox):
    """Position (fx, fy) dans l'image, 0-1, origine en haut a gauche. Exacte par construction."""
    lon0, lat0, lon1, lat1 = bbox
    return (lon - lon0) / (lon1 - lon0), (lat1 - lat) / (lat1 - lat0)


def render_map(out_png, bbox, highlight=None, labels=None, markers=None, width_px=1800,
               base_alpha=0.30, sea=None, label_size=13, marker_size=11):
    """Rend la carte en PNG (fond transparent sauf si `sea` est une couleur).
    highlight : {nom_pays: couleur} en pleine opacite ; les autres pays sont estompes.
    labels    : {nom_pays: texte affiche} pose au centre de la partie visible du pays.
    markers   : [dict(lon, lat, label, color, dx, dy)] ; dx/dy decalent l'etiquette en points.
    Renvoie (largeur_px, hauteur_px)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.patheffects as pe
    from matplotlib.patches import Polygon

    highlight = highlight or {}
    labels = labels or {}
    markers = markers or []
    countries = _load()
    for name in list(highlight) + list(labels):
        if name not in countries:
            close = country_names(name[:4])
            raise ValueError("Pays inconnu : %r. Proches : %s" % (name, ", ".join(close) or "aucun"))
    lon0, lat0, lon1, lat1 = bbox
    w_px, h_px = figure_size(bbox, width_px)
    dpi = 200
    fig = plt.figure(figsize=(w_px / dpi, h_px / dpi), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])                 # l'axe remplit tout le canevas
    ax.set_xlim(lon0, lon1)
    ax.set_ylim(lat0, lat1)
    ax.axis("off")
    if sea:
        fig.patch.set_facecolor(sea)
        ax.set_facecolor(sea)
    halo = [pe.withStroke(linewidth=3, foreground="white")]
    centers = {}
    for name, rings in countries.items():
        hit = name in highlight
        color = highlight.get(name, BASE)
        best = None
        for outer, pts in rings:
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            if max(xs) < lon0 or min(xs) > lon1 or max(ys) < lat0 or min(ys) > lat1:
                continue
            if not outer:                          # trou : repeint en blanc / mer
                ax.add_patch(Polygon(pts, closed=True, facecolor=sea or "white", edgecolor="none",
                                     zorder=2))
                continue
            ax.add_patch(Polygon(pts, closed=True, facecolor=color,
                                 alpha=1.0 if hit else base_alpha, edgecolor="none", zorder=1))
            ax.add_patch(Polygon(pts, closed=True, fill=False, edgecolor="white",
                                 linewidth=1.0 if hit else 0.6, zorder=3))
            cx = [min(max(x, lon0), lon1) for x in xs]
            cy = [min(max(y, lat0), lat1) for y in ys]
            area = (max(cx) - min(cx)) * (max(cy) - min(cy))
            if best is None or area > best[0]:
                best = (area, (min(cx) + max(cx)) / 2.0, (min(cy) + max(cy)) / 2.0)
        if best:
            centers[name] = best[1:]
    for name, text in labels.items():
        if name in centers:
            hit = name in highlight
            ax.text(centers[name][0], centers[name][1], text, ha="center", va="center",
                    fontsize=label_size if hit else label_size - 2, fontweight="bold",
                    color="white" if hit else NAVY, zorder=5,
                    path_effects=None if hit else halo, family="DejaVu Sans")
    for mk in markers:
        col = mk.get("color", NAVY)
        ax.plot([mk["lon"]], [mk["lat"]], marker="o", markersize=marker_size, color=col,
                markeredgecolor="white", markeredgewidth=1.5, zorder=6)
        if mk.get("label"):
            ax.annotate(mk["label"], (mk["lon"], mk["lat"]), xytext=(mk.get("dx", 9), mk.get("dy", 7)),
                        textcoords="offset points", fontsize=label_size - 1, fontweight="bold",
                        color=NAVY, zorder=7, path_effects=halo, family="DejaVu Sans")
    fig.savefig(out_png, dpi=dpi, transparent=not sea)
    plt.close(fig)
    return w_px, h_px


def content_bbox(png):
    """Boite englobante reelle du contenu non transparent : controle a posteriori d'une carte."""
    from PIL import Image
    with Image.open(png) as im:
        return im.convert("RGBA").getchannel("A").getbbox(), im.size


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--pays":
        print("\n".join(country_names(sys.argv[2] if len(sys.argv) > 2 else None)))
    else:
        print(__doc__)
