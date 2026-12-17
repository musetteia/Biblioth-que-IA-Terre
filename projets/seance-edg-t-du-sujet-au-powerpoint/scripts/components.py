# -*- coding: utf-8 -*-
"""
Bibliotheque de composants EDG-T (python-pptx).

Calibree sur le support de reference « IA_EDG-T_v2.pptx » (geometrie, couleurs et
tailles relevees dans le fichier, pas estimees). Toutes les cotes sont en pouces,
sur une diapositive 16:9 de 13,333 x 7,5 in.

Usage type (voir build_exemple.py pour un support complet) :

    import components as C
    prs = C.new_presentation()
    C.add_title_slide(prs, "Titre", "Sous-titre", "12 janvier 2027")
    s, top = C.content_slide(prs, "I. Label : complement du titre")
    top = C.add_two_column(s, top, {...}, {...})
    C.add_sowhat(s, "Implication pour la suite.")
    C.add_source(s, "defense.gouv.fr - Revue nationale strategique 2025 (A)")
    C.set_notes(s, "Points de discours.")
    problemes = C.audit(prs)        # controle geometrique avant rendu
    prs.save("sortie.pptx")

Convention : chaque fonction add_* prend (slide, top, donnees...) et renvoie la
cote y du bas du bloc pose, pour chainer les blocs sans calcul a la main.
"""
import os
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

# --------------------------------------------------------------------------- charte
GREEN = "375623"        # bandeau, accent principal (releve dans le fichier de reference)
NAVY = "122238"         # titres de carte, corps de texte
MAROON = "8A2B2B"       # accent secondaire : alerte, risque, rupture
GREY = "5A6B7A"         # texte discret, legendes, sources
CARD_BG = "F4F6F8"      # fond des cartes
RULE = "D0D5DA"         # filets, bordures de tableau
GOLD = "B8860B"         # bordure et label « So What ? »
GOLD_BG = "FBF3D9"      # fond « So What ? », ligne de tableau mise en avant
BROWN = "6F5E54"        # numero de diapositive
WHITE = "FFFFFF"
ALERT = "C0392B"        # phrase « punch » en bas de carte

FONT = "Arial"

SLIDE_W, SLIDE_H = 13.333, 7.5
MARGIN = 0.35
CONTENT_W = 12.63                 # de 0,35 a 12,98
BAND_H = 0.97                     # hauteur du bandeau vert
Y_SUBTITLE, H_SUBTITLE = 1.07, 0.55
TOP_WITH_SUBTITLE = 1.72          # premiere cote utile sous un sous-titre d'une ligne
TOP_NO_SUBTITLE = 1.22            # premiere cote utile sans sous-titre
SOWHAT_BOTTOM = 6.70              # bas de la box « So What ? »
Y_SOURCE, H_SOURCE = 6.82, 0.25
Y_FOOTER, H_FOOTER = 7.10, 0.22
FOOTER_TEXT = "École de Guerre – Terre  /  P 140-1  /  SI VIS PACEM PARA BELLUM"
GAP = 0.15                        # espace minimal entre deux blocs

# Tailles (pt) relevees sur le support de reference.
T = {
    "banner": 22, "subtitle": 18, "card_title": 18, "body": 12, "small": 10,
    "label": 10, "stat": 26, "stat_legend": 9, "sowhat_label": 13, "sowhat": 12,
    "source": 9, "footer": 8, "callout_label": 12, "callout": 11, "table": 10,
    "table_head": 10, "title": 38, "title_sub": 24, "title_band": 20,
}

# --------------------------------------------------------------------------- mesure du texte
_FONT_FILES = {
    False: ["/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
            "C:/Windows/Fonts/arial.ttf", "/Library/Fonts/Arial.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf"],
    True: ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
           "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
           "C:/Windows/Fonts/arialbd.ttf", "/Library/Fonts/Arial Bold.ttf",
           "/System/Library/Fonts/Supplemental/Arial Bold.ttf"],
}
_font_cache = {}


def _pil_font(bold):
    if bold in _font_cache:
        return _font_cache[bold]
    font = None
    try:
        from PIL import ImageFont
        for path in _FONT_FILES[bold]:
            if os.path.exists(path):
                font = ImageFont.truetype(path, 200)
                break
    except Exception:
        font = None
    _font_cache[bold] = font
    return font


def text_width(text, pt, bold=False):
    """Largeur d'une ligne de texte en pouces (Liberation Sans = metriques d'Arial)."""
    font = _pil_font(bold)
    if font is None:                       # repli : largeur moyenne d'un caractere Arial
        return len(text) * pt * (0.56 if bold else 0.52) / 72.0
    return font.getlength(text) / 200.0 * pt / 72.0


def count_lines(text, pt, width, bold=False):
    """Nombre de lignes qu'occupe `text` dans une zone de `width` pouces."""
    total = 0
    for para in str(text).split("\n"):
        words = para.split(" ")
        line, n = "", 1
        for w in words:
            trial = (line + " " + w) if line else w
            if text_width(trial, pt, bold) <= width or not line:
                line = trial
            else:
                n += 1
                line = w
        total += n
    return total


def line_height(pt):
    return pt * 1.2 / 72.0


def text_height(text, pt, width, bold=False, space_after=0):
    """Hauteur en pouces d'un texte (liste de paragraphes ou chaine) dans `width`."""
    paras = text if isinstance(text, (list, tuple)) else [text]
    h = 0.0
    for p in paras:
        h += count_lines(_plain(p), pt, width, bold) * line_height(pt) + space_after / 72.0
    return h


def _plain(p):
    if isinstance(p, str):
        return p
    return "".join(r[0] if isinstance(r, (list, tuple)) else str(r) for r in p)


# --------------------------------------------------------------------------- registre (audit)
_REG = {}       # slide_id -> liste de blocs (nom, x, y, w, h)
_TEXTS = {}     # slide_id -> liste de zones de texte (nom, x, y, w, h, hauteur estimee)
_META = {}      # slide_id -> dict(kind, title, sowhat, source)


def _reg(slide, name, x, y, w, h):
    _REG.setdefault(slide.slide_id, []).append((name, x, y, w, h))


def _meta(slide):
    return _META.setdefault(slide.slide_id, {"kind": "content"})


# --------------------------------------------------------------------------- primitives
def _rgb(hex_):
    return RGBColor.from_string(hex_.replace("#", "").upper())


def _no_shadow(shape):
    """Supprime toute ombre : effectLst vide (PowerPoint) et retrait du <p:style> herite du
    theme (LibreOffice l'applique sinon au rendu de controle)."""
    try:
        shape.shadow.inherit = False
    except Exception:
        pass
    style = shape._element.find(qn("p:style"))
    if style is not None:
        shape._element.remove(style)


def _rect(slide, x, y, w, h, fill=CARD_BG, line=NAVY, line_w=1.0, rounded=True, radius=0.07):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        shp.adjustments[0] = max(0.0, min(0.5, radius / max(0.01, min(w, h))))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = _rgb(fill)
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = _rgb(line)
        shp.line.width = Pt(line_w)
    _no_shadow(shp)
    return shp


def _line(slide, x1, y1, x2, y2, color=GREEN, width=1.0):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    ln.line.color.rgb = _rgb(color)
    ln.line.width = Pt(width)
    _no_shadow(ln)
    return ln


_ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
_ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def _text(slide, x, y, w, h, paras, size=None, bold=False, color=NAVY, align="l", anchor="m",
          italic=False, space_after=0, name=None, check=True):
    """Zone de texte sans marge interne. `paras` : chaine, ou liste de paragraphes ; un
    paragraphe est une chaine ou une liste de segments (texte, {size, bold, italic, color})."""
    size = size or T["body"]
    if isinstance(paras, str):
        paras = [paras]
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = _ANCHOR[anchor]
    est = 0.0
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = _ALIGN[align]
        if space_after and i < len(paras) - 1:
            p.space_after = Pt(space_after)
        runs = [(para, {})] if isinstance(para, str) else para
        psize, pbold = size, bold
        for seg in runs:
            txt, opt = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run()
            r.text = txt
            f = r.font
            f.name = FONT
            f.size = Pt(opt.get("size", size))
            f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", italic)
            f.color.rgb = _rgb(opt.get("color", color))
            psize = max(psize, opt.get("size", size))
            pbold = pbold or opt.get("bold", bold)
        est += count_lines(_plain(para), psize, w, pbold) * line_height(psize)
        if space_after and i < len(paras) - 1:
            est += space_after / 72.0
    if check:
        _TEXTS.setdefault(slide.slide_id, []).append((name or _plain(paras[0])[:30], x, y, w, h, est))
    return box


def _picture(slide, path, x, y, w=None, h=None):
    kw = {}
    if w is not None:
        kw["width"] = Inches(w)
    if h is not None:
        kw["height"] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)


def fit_picture(path, box_w, box_h):
    """Dimensions (w, h) en pouces d'une image inscrite dans une boite, ratio conserve."""
    from PIL import Image
    with Image.open(path) as im:
        iw, ih = im.size
    ratio = iw / float(ih)
    if box_w / box_h > ratio:
        return box_h * ratio, box_h
    return box_w, box_w / ratio


def _arrow(slide, x, y, w, h, color=GREEN, label=None, shape=MSO_SHAPE.RIGHT_ARROW):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = _rgb(color)
    shp.line.color.rgb = _rgb(color)
    _no_shadow(shp)
    if label:
        tf = shp.text_frame
        tf.margin_left = tf.margin_right = Inches(0.02)
        tf.margin_top = tf.margin_bottom = 0
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = label
        r.font.name, r.font.size, r.font.bold = FONT, Pt(9), True
        r.font.color.rgb = _rgb(WHITE)
    return shp


def _slide_number(slide):
    box = slide.shapes.add_textbox(Inches(12.38), Inches(Y_FOOTER), Inches(0.6), Inches(H_FOOTER))
    tf = box.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    xml = ('<a:fld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
           'id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum">'
           '<a:rPr lang="fr-FR" sz="1000" b="1"><a:solidFill><a:srgbClr val="%s"/></a:solidFill>'
           '<a:latin typeface="Arial"/></a:rPr><a:t>‹N°›</a:t></a:fld>' % BROWN)
    p._p.append(etree.fromstring(xml))
    return box


# --------------------------------------------------------------------------- presentation, diapositives
def new_presentation():
    """Presentation vide au format du support de reference (16:9, 13,333 x 7,5 in)."""
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    _REG.clear(); _TEXTS.clear(); _META.clear()
    return prs


def _blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def split_title(full):
    """« Label : complement » -> (label, complement). Sans separateur : (titre, None)."""
    m = re.match(r"^(.*?)\s+:\s+(.*)$", full.strip())
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return full.strip(), None


BANNER_TEXT_W = 11.15      # largeur utile du titre dans le bandeau (entre les deux insignes)


def banner_fits(label):
    return text_width(label, T["banner"], True) <= BANNER_TEXT_W


def _footer(slide, number=True):
    _text(slide, MARGIN, Y_FOOTER, CONTENT_W, H_FOOTER, FOOTER_TEXT, size=T["footer"], color=GREEN,
          align="c", check=False)
    if number:
        _slide_number(slide)


def content_slide(prs, title, subtitle=None, number=True):
    """Diapositive de contenu : bandeau vert + insignes + titre, sous-titre hors bandeau, pied
    de page. `title` peut etre « Label : complement » (le complement devient le sous-titre).
    Renvoie (slide, top) ou top est la premiere cote y disponible pour le contenu."""
    label, comp = split_title(title)
    if subtitle is None:
        subtitle = comp
    else:
        label = title.strip()
    if subtitle:
        subtitle = subtitle[0].upper() + subtitle[1:]
    s = _blank(prs)
    _rect(s, 0, 0, SLIDE_W, BAND_H, fill=GREEN, line=GREEN, rounded=False)
    _picture(s, os.path.join(ASSETS, "insigne_edg_t.png"), 0.18, 0.10, h=0.76)
    _picture(s, os.path.join(ASSETS, "logo_cems_t.png"), 12.26, 0.03, w=0.92)
    _text(s, 0.93, 0, BANNER_TEXT_W, BAND_H, label, size=T["banner"], bold=True, color=WHITE,
          name="titre bandeau", check=False)
    m = _meta(s)
    m.update(kind="content", title=label, banner_ok=banner_fits(label))
    top = TOP_NO_SUBTITLE
    if subtitle:
        n = count_lines(subtitle, T["subtitle"], CONTENT_W, True)
        h = max(H_SUBTITLE, n * line_height(T["subtitle"]) + 0.2)
        _text(s, MARGIN, Y_SUBTITLE, CONTENT_W, h, subtitle, size=T["subtitle"], bold=True,
              color=GREEN, name="sous-titre")
        top = Y_SUBTITLE + h + 0.10          # recalcule sur le texte reel (1 ou 2 lignes)
        _reg(s, "sous-titre", MARGIN, Y_SUBTITLE, CONTENT_W, h)
    _footer(s, number)
    return s, top


def _title_block(s, title):
    """Titre de la diapositive de titre : 38 pt sur une ligne si possible, sinon reduit jusqu'a
    30 pt, sinon deux lignes a 30 pt avec l'insigne abaisse. Renvoie le haut de l'insigne."""
    size = T["title"]
    while size > 30 and text_width(title, size, True) > CONTENT_W:
        size -= 2
    if text_width(title, size, True) <= CONTENT_W:
        _text(s, MARGIN, 1.08, CONTENT_W, 1.40, title, size=size, bold=True, color=NAVY,
              align="c", name="titre")
        return 2.11, 2.54
    _text(s, MARGIN, 0.95, CONTENT_W, 1.30, title, size=30, bold=True, color=NAVY, align="c",
          name="titre")
    return 2.38, 2.30


def _title_frame(s, title, subtitle=None, date=None):
    _picture(s, os.path.join(ASSETS, "logo_ministere.png"), 0.10, 0.10, w=1.25)
    _picture(s, os.path.join(ASSETS, "logo_cems_t.png"), 12.26, 0.03, w=0.92)
    iy, iw = _title_block(s, title)
    _picture(s, os.path.join(ASSETS, "insigne_edg_t.png"), (SLIDE_W - iw) / 2.0, iy, w=iw)
    if subtitle:
        size = T["title_sub"]
        while size > 18 and text_width(subtitle, size) > CONTENT_W:
            size -= 2
        _text(s, MARGIN, 5.50, CONTENT_W, 0.70, subtitle, size=size, color=GREY, align="c",
              name="sous-titre")
    _rect(s, 0, 6.51, SLIDE_W, 0.99, fill=GREEN, line=None, rounded=False)
    _text(s, 2.6, 6.51, SLIDE_W - 5.2, 0.99,
          ["École de Guerre – Terre / P 140-1", "SI VIS PACEM PARA BELLUM"],
          size=T["title_band"], bold=True, color=WHITE, align="c", check=False)
    if date:
        _text(s, 0.25, 6.51, 2.3, 0.99, date, size=12, color=WHITE, anchor="m", check=False)


def add_title_slide(prs, title, subtitle=None, date=None):
    """Diapositive de titre : logos, titre, insigne, sous-titre, bande verte de promotion."""
    s = _blank(prs)
    _meta(s).update(kind="title", title=title)
    _title_frame(s, title, subtitle, date)
    return s


def add_closing_slide(prs, text="Questions ?"):
    s = _blank(prs)
    _meta(s).update(kind="closing", title=text)
    _title_frame(s, text)
    return s


_ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def add_plan_slide(prs, sections, title="Plan"):
    """Plan : `sections` = [("Partie", ["sous-partie", ...]), ...]. Numerotation I. / 1)."""
    s, top = content_slide(prs, title, number=True)
    _meta(s)["kind"] = "plan"
    n_lines = sum(1 + len(sub) for _, sub in sections)
    two_cols = n_lines > 14
    cols = [sections]
    if two_cols:
        half, acc, cut = n_lines / 2.0, 0, len(sections)
        for i, (_, sub) in enumerate(sections):
            acc += 1 + len(sub)
            if acc >= half:
                cut = i + 1
                break
        cols = [sections[:cut], sections[cut:]]
    per_col = max(sum(1 + len(sub) for _, sub in c) for c in cols)
    avail = 6.85 - (top + 0.15)
    pitch = min(0.42, avail / per_col)
    size_main = 18 if pitch >= 0.36 else 16
    size_sub = size_main - 2
    col_w = (CONTENT_W - 1.5) / len(cols)
    idx = 0
    for ci, col in enumerate(cols):
        x0 = 1.1 + ci * col_w
        y = top + 0.15
        for name, subs in col:
            _text(s, x0, y, 0.6, pitch, _ROMAN[idx] + ".", size=size_main, bold=True, color=GREEN,
                  check=False)
            _text(s, x0 + 0.6, y, col_w - 0.8, pitch, name, size=size_main, bold=True, color=NAVY,
                  name="plan")
            y += pitch
            for j, sub in enumerate(subs):
                _text(s, x0 + 0.6, y, 0.45, pitch, "%d)" % (j + 1), size=size_sub, color=GREY,
                      check=False)
                _text(s, x0 + 1.05, y, col_w - 1.25, pitch, sub, size=size_sub, color=NAVY, name="plan")
                y += pitch
            idx += 1
    _reg(s, "plan", 1.1, top + 0.15, CONTENT_W - 1.5, per_col * pitch)
    return s


def set_notes(slide, text):
    """Notes du presentateur (points de discours). Chaine ou liste de paragraphes."""
    if isinstance(text, (list, tuple)):
        text = "\n".join(text)
    slide.notes_slide.notes_text_frame.text = text
    _meta(slide)["notes"] = True


# --------------------------------------------------------------------------- elements obligatoires
def sowhat_height(text):
    w = CONTENT_W - 0.24
    full = "So What ?  " + text
    n = count_lines(full, T["sowhat"] + 0.4, w)
    return max(0.62, n * line_height(T["sowhat"]) + 0.34)


def content_bottom(sowhat_text=None):
    """Cote y maximale du contenu : au-dessus de la box « So What ? » (ou de la source)."""
    if sowhat_text:
        return SOWHAT_BOTTOM - sowhat_height(sowhat_text) - GAP
    return Y_SOURCE - 0.08


def add_sowhat(slide, text, top=None):
    """Box « So What ? » : implication (jamais un rappel du fait). Ancree en bas de la zone de
    contenu par defaut ; `top` permet de la remonter sous un contenu court."""
    h = sowhat_height(text)
    y = (SOWHAT_BOTTOM - h) if top is None else top
    _rect(slide, MARGIN, y, CONTENT_W, h, fill=GOLD_BG, line=GOLD, line_w=1.5, rounded=False)
    _text(slide, MARGIN + 0.12, y + 0.04, CONTENT_W - 0.24, h - 0.08,
          [[("So What ?  ", {"size": T["sowhat_label"], "bold": True, "italic": True, "color": GOLD}),
            (text, {"size": T["sowhat"], "color": NAVY})]], size=T["sowhat"], name="so what")
    _reg(slide, "so what", MARGIN, y, CONTENT_W, h)
    _meta(slide)["sowhat"] = True
    return y + h


def add_source(slide, text):
    """Ligne de source en pied de page, avec indice de fiabilite (A)-(D) apres chaque source."""
    _text(slide, MARGIN, Y_SOURCE, CONTENT_W, H_SOURCE, text, size=T["source"], italic=True,
          color=GREY, name="source")
    m = _meta(slide)
    m["source"] = text
    return Y_SOURCE + H_SOURCE


# --------------------------------------------------------------------------- cartes et encadres
def card_height(title, bullets, w, body_size=None, punch=None, title_size=None, spacing=5):
    """Hauteur minimale d'une carte (titre + puces + phrase punch)."""
    body_size = body_size or T["body"]
    title_size = title_size or T["card_title"]
    h = 0.10
    if title:
        h += count_lines(title, title_size, w - 0.2, True) * line_height(title_size) + 0.10
    if bullets:
        h += text_height(bullets, body_size, w - 0.24, space_after=spacing)
    if punch:
        h += 0.12 + count_lines(punch, 14, w - 0.24, True) * line_height(14)
    return h + 0.14


def add_card(slide, x, y, w, h, title=None, bullets=None, title_color=NAVY, body_size=None,
             punch=None, image=None, fill=CARD_BG, line=NAVY, text_color=NAVY, title_size=None,
             align="l", spacing=5, register=True, auto_grow=True):
    """Carte arrondie : titre centre, lignes de texte, phrase « punch » optionnelle en bas,
    image optionnelle sous le texte. Le texte est centre verticalement si la carte est haute."""
    body_size = body_size or T["body"]
    title_size = title_size or T["card_title"]
    bullets = list(bullets or [])
    _rect(slide, x, y, w, h, fill=fill, line=line)
    cy = y + 0.08
    if title:
        th = count_lines(title, title_size, w - 0.2, True) * line_height(title_size) + 0.08
        _text(slide, x + 0.10, cy, w - 0.20, th, title, size=title_size, bold=True,
              color=title_color, align="c", name="titre carte")
        cy += th + 0.02
    body_h = text_height(bullets, body_size, w - 0.24, space_after=spacing) if bullets else 0
    punch_h = (count_lines(punch, 14, w - 0.24, True) * line_height(14) + 0.10) if punch else 0
    avail = y + h - 0.10 - cy
    if image:
        if bullets:
            _text(slide, x + 0.12, cy, w - 0.24, body_h + 0.02, bullets, size=body_size,
                  color=text_color, anchor="t", space_after=spacing, align=align, name="carte")
            cy += body_h + 0.10
        ih_max = y + h - 0.12 - cy - punch_h
        if ih_max > 0.4:
            iw, ih = fit_picture(image, w - 0.5, ih_max)
            _picture(slide, image, x + (w - iw) / 2.0, cy + (ih_max - ih) / 2.0, w=iw)
    elif bullets:
        body_box_h = avail - punch_h
        if auto_grow and body_box_h > body_h * 1.5:
            # carte haute, texte court : on agrandit le corps (15 pt au plus) et on aere les
            # lignes pour que le contenu occupe la carte, comme sur le support de reference,
            # au lieu d'un bloc de petit texte colle sous le titre
            for size_try in (15, 14, 13):
                if size_try > body_size and \
                        text_height(bullets, size_try, w - 0.24, space_after=6) <= body_box_h * 0.8:
                    body_size = size_try
                    break
            base = text_height(bullets, body_size, w - 0.24, space_after=0)
            if len(bullets) > 1:
                spacing = int(max(6, min(26, (body_box_h * 0.72 - base) * 72.0 / (len(bullets) - 1))))
            body_h = text_height(bullets, body_size, w - 0.24, space_after=spacing)
        # sans titre, un texte court est centre dans une carte haute ; sous un titre, il le suit
        anchor = "m" if (not title and h > 2.5 and body_box_h > body_h + 0.3) else "t"
        pad = min(0.22, max(0.06, (body_box_h - body_h) * 0.25)) if anchor == "t" else 0
        _text(slide, x + 0.12, cy + pad, w - 0.24,
              max(body_box_h - pad, 0.1), bullets, size=body_size,
              color=text_color, anchor=anchor, space_after=spacing, align=align, name="carte")
    if punch:
        _text(slide, x + 0.12, y + h - 0.10 - punch_h, w - 0.24, punch_h, punch, size=14, bold=True,
              color=ALERT, align="c", name="punch")
    if register:
        _reg(slide, "carte", x, y, w, h)
    return y + h


def callout_height(label, text, w=CONTENT_W):
    paras = text if isinstance(text, (list, tuple)) else [text]
    h = 0.10 + line_height(T["callout_label"]) + 0.08
    h += text_height(paras, T["callout"], w - 0.24, space_after=2)
    return h + 0.12


def add_callout(slide, top, label, text, left=MARGIN, width=CONTENT_W, height=None):
    """Encadre factuel isole (« A noter », « Doctrine »...) : label gras sur sa propre ligne,
    puis le corps du texte. Renvoie le bas du bloc."""
    paras = list(text) if isinstance(text, (list, tuple)) else [text]
    h = height or callout_height(label, paras, width)
    _rect(slide, left, top, width, h, fill=CARD_BG, line=NAVY)
    _text(slide, left + 0.12, top + 0.09, width - 0.24, line_height(T["callout_label"]) + 0.04,
          label, size=T["callout_label"], bold=True, color=NAVY, name="label encadre")
    y = top + 0.09 + line_height(T["callout_label"]) + 0.10
    _text(slide, left + 0.12, y, width - 0.24, top + h - 0.08 - y, paras, size=T["callout"],
          color=NAVY, anchor="t", space_after=2, name="encadre")
    _reg(slide, "encadre", left, top, width, h)
    return top + h


def add_dark_box(slide, top, label, paragraphs, height=None, left=MARGIN, width=CONTENT_W):
    """Bloc de synthese sur fond bleu nuit (diapositive finale : la question ouverte)."""
    paras = list(paragraphs) if isinstance(paragraphs, (list, tuple)) else [paragraphs]
    need = 0.20 + line_height(14) + 0.12 + text_height(paras, 13, width - 0.4, space_after=8) + 0.2
    h = height or need
    _rect(slide, left, top, width, h, fill=NAVY, line=NAVY, radius=0.10)
    _text(slide, left + 0.20, top + 0.16, width - 0.4, line_height(14) + 0.06, label, size=14,
          bold=True, color=GOLD, name="label synthese")
    y = top + 0.16 + line_height(14) + 0.14
    _text(slide, left + 0.20, y, width - 0.4, top + h - 0.12 - y, paras, size=13, color=WHITE,
          anchor="t", space_after=8, name="synthese")
    _reg(slide, "synthese", left, top, width, h)
    return top + h


# --------------------------------------------------------------------------- LAYOUT 1 : deux colonnes
def add_two_column(slide, top, left, right, connector="arrow", label=None, height=None,
                   bottom=None, body_size=None):
    """Deux cartes cote a cote reliees par une fleche (ou « vs »).
    left / right : dict(title, bullets, title_color, punch, image).
    connector : "arrow" (cause -> effet), "vs" (opposition), "both" (double fleche).
    `label` : texte dans la fleche (ex. « DEMAIN »), sans retour a la ligne.
    Hauteur : `height`, ou jusqu'a `bottom`, ou calculee sur la carte la plus dense."""
    mid = 1.10
    if label:
        mid = max(mid, text_width(label, 9, True) + 0.75)
    w = (CONTENT_W - mid) / 2.0
    if height is None and bottom is not None:
        height = bottom - top
    if height is None:
        height = max(card_height(c.get("title"), c.get("bullets"), w, body_size, c.get("punch"))
                     for c in (left, right))
        if left.get("image") or right.get("image"):
            height += 1.9
    for c, x in ((left, MARGIN), (right, MARGIN + w + mid)):
        add_card(slide, x, top, w, height, c.get("title"), c.get("bullets"),
                 title_color=c.get("title_color", NAVY), body_size=body_size, punch=c.get("punch"),
                 image=c.get("image"))
    cx, cy = MARGIN + w, top + height / 2.0
    if connector == "vs":
        _text(slide, cx, cy - 0.2, mid, 0.4, label or "vs", size=16, bold=True, color=GREEN,
              align="c", check=False)
    elif connector == "both":
        _arrow(slide, cx + 0.10, cy - 0.25, mid - 0.20, 0.50, shape=MSO_SHAPE.LEFT_RIGHT_ARROW)
    else:
        _arrow(slide, cx + 0.10, cy - 0.25, mid - 0.20, 0.50, label=label)
    return top + height


# --------------------------------------------------------------------------- LAYOUT 2 : chiffres cles
STAT_STRIP_H = 1.30


def _stat_size(value, w, base):
    size = base
    while size > 18 and text_width(value, size, True) > w - 0.2:
        size -= 2
    return size


def add_stat_strip(slide, top, stats, left=MARGIN, width=CONTENT_W):
    """Rangee de chiffres cles sans cadre : grand chiffre, barre d'accent de largeur fixe,
    legende en majuscules. stats = [(valeur, legende), ...] (2 a 4). Empreinte : 1,30 in."""
    n = len(stats)
    col = width / n
    for i, (value, legend) in enumerate(stats):
        x = left + i * col
        size = _stat_size(value, col, T["stat"])
        _text(slide, x + 0.1, top, col - 0.2, 0.60, value, size=size, bold=True, color=GREEN,
              align="c", name="chiffre")
        bar = min(0.55, col * 0.45)
        _line(slide, x + col / 2.0 - bar / 2.0, top + 0.66, x + col / 2.0 + bar / 2.0, top + 0.66,
              color=GREEN, width=2.0)
        _text(slide, x + 0.2, top + 0.76, col - 0.4, 0.48, legend.upper(), size=T["stat_legend"],
              color=GREY, align="c", anchor="t", name="legende chiffre")
        if i:
            _line(slide, x, top, x, top + STAT_STRIP_H, color=RULE, width=1.0)
    _reg(slide, "chiffres cles", left, top, width, STAT_STRIP_H)
    return top + STAT_STRIP_H


def add_stat_cards(slide, top, stats, left=MARGIN, width=CONTENT_W, height=1.45):
    """Variante bordee : cartes statistiques (2 a 4), quand les chiffres doivent etre regroupes
    ou separes d'un autre bloc sur la meme diapositive."""
    n = len(stats)
    gap = 0.20
    w = (width - gap * (n - 1)) / n
    for i, (value, legend) in enumerate(stats):
        x = left + i * (w + gap)
        _rect(slide, x, top, w, height)
        size = _stat_size(value, w, T["stat"])
        _text(slide, x + 0.1, top + 0.14, w - 0.2, 0.55, value, size=size, bold=True, color=GREEN,
              align="c", name="chiffre")
        bar = min(0.55, w * 0.45)
        _line(slide, x + w / 2.0 - bar / 2.0, top + 0.76, x + w / 2.0 + bar / 2.0, top + 0.76,
              color=GREEN, width=2.0)
        _text(slide, x + 0.15, top + 0.86, w - 0.3, height - 0.96, legend, size=T["small"],
              color=GREY, align="c", anchor="t", name="legende chiffre")
    _reg(slide, "cartes chiffres", left, top, width, height)
    return top + height


# --------------------------------------------------------------------------- LAYOUT 3 : frises
def add_timeline(slide, top, events, left=MARGIN, width=CONTENT_W):
    """Frise horizontale. events = [dict(label, title, detail), ...].
    Moins de 5 evenements : mode carte (mini-cartes bordees, alternees dessus / dessous).
    5 evenements et plus : mode nu (texte alterne de part et d'autre de la ligne)."""
    n = len(events)
    pitch = width / n
    if n < 5:
        cw = min(2.9, pitch * 1.75 if n > 2 else pitch - 0.3)
        ch = 1.10
        for e in events:
            need = 0.08 + 0.28 + 0.30 + count_lines(e.get("detail", ""), 10, cw - 0.16) * line_height(10) + 0.10
            ch = max(ch, need)
        stub = 0.22
        mid_y = top + ch + stub
        _line(slide, left, mid_y, left + width, mid_y, color=GREEN, width=2.0)
        for i, e in enumerate(events):
            cx = left + pitch * (i + 0.5)
            x = min(max(cx - cw / 2.0, left), left + width - cw)
            above = (i % 2 == 0)
            cy = top if above else mid_y + stub
            _line(slide, cx, mid_y - (stub if above else 0), cx, mid_y + (0 if above else stub),
                  color=GREEN, width=1.0)
            node = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.12), Inches(mid_y - 0.12),
                                          Inches(0.24), Inches(0.24))
            node.fill.solid(); node.fill.fore_color.rgb = _rgb(e.get("color", GREEN))
            node.line.color.rgb = _rgb(e.get("color", GREEN)); _no_shadow(node)
            _rect(slide, x, cy, cw, ch)
            _text(slide, x + 0.08, cy + 0.05, cw - 0.16, 0.28, e.get("label", ""), size=T["label"],
                  bold=True, color=GREEN, align="c", name="frise label")
            _text(slide, x + 0.08, cy + 0.34, cw - 0.16, 0.28, e.get("title", ""), size=11, bold=True,
                  color=NAVY, align="c", name="frise titre")
            _text(slide, x + 0.08, cy + 0.64, cw - 0.16, ch - 0.70, e.get("detail", ""), size=10,
                  color=GREY, align="c", anchor="t", name="frise detail")
        total = 2 * ch + 2 * stub
    else:
        bw = min(pitch * 1.85, 3.2)
        bh = 0.34
        for e in events:
            lines = count_lines(e.get("title", ""), 10, bw - 0.1, True) + \
                count_lines(e.get("detail", ""), 9, bw - 0.1)
            bh = max(bh, 0.24 + lines * line_height(10) + 0.04)
        stub = 0.18
        mid_y = top + bh + stub
        _line(slide, left, mid_y, left + width, mid_y, color=GREEN, width=2.0)
        for i, e in enumerate(events):
            cx = left + pitch * (i + 0.5)
            x = min(max(cx - bw / 2.0, left), left + width - bw)
            above = (i % 2 == 0)
            node = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.09), Inches(mid_y - 0.09),
                                          Inches(0.18), Inches(0.18))
            node.fill.solid(); node.fill.fore_color.rgb = _rgb(e.get("color", GREEN))
            node.line.color.rgb = _rgb(e.get("color", GREEN)); _no_shadow(node)
            _line(slide, cx, mid_y - (stub if above else 0), cx, mid_y + (0 if above else stub),
                  color=GREEN, width=1.0)
            paras = [[(e.get("label", ""), {"size": T["label"], "bold": True, "color": GREEN})],
                     [(e.get("title", ""), {"size": 10, "bold": True, "color": NAVY})]]
            if e.get("detail"):
                paras.append([(e["detail"], {"size": 9, "color": GREY})])
            cy = top if above else mid_y + stub
            _text(slide, x + 0.05, cy, bw - 0.1, bh, paras, size=10, align="c",
                  anchor="b" if above else "t", name="frise")
        total = 2 * bh + 2 * stub
    _reg(slide, "frise", left, top, width, total)
    return top + total


def add_vertical_timeline(slide, top, rows, left=MARGIN, width=4.4, height=None, bottom=None):
    """Frise verticale (serie longue datee). rows = [(date, valeur, texte), ...]. La derniere
    ligne peut etre mise en alerte en passant un 4e element True."""
    if height is None:
        height = (bottom - top) if bottom else 0.48 * len(rows)
    pitch = height / len(rows)
    x_dot = left + 0.10
    _line(slide, x_dot, top + pitch / 2.0, x_dot, top + height - pitch / 2.0, color=GREEN, width=1.5)
    for i, row in enumerate(rows):
        date, value, text = row[0], row[1], row[2]
        alert = len(row) > 3 and row[3]
        cy = top + pitch * (i + 0.5)
        col = MAROON if alert else GREEN
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x_dot - 0.10), Inches(cy - 0.10),
                                     Inches(0.20), Inches(0.20))
        dot.fill.solid(); dot.fill.fore_color.rgb = _rgb(col); dot.line.color.rgb = _rgb(col)
        _no_shadow(dot)
        _text(slide, left + 0.28, cy - pitch / 2.0, 0.55, pitch, date, size=9, bold=True, color=GREEN,
              check=False)
        vw = max(0.6, max(text_width(r[1], 10, True) for r in rows) + 0.1)
        _text(slide, left + 0.85, cy - pitch / 2.0, vw, pitch, value, size=10, bold=True, color=NAVY,
              check=False)
        _text(slide, left + 0.95 + vw, cy - pitch / 2.0, width - 0.95 - vw, pitch, text, size=11,
              color=GREY, name="frise verticale")
    _reg(slide, "frise verticale", left, top, width, height)
    return top + height


# --------------------------------------------------------------------------- LAYOUT 4 : image + texte
def add_image(slide, path, left, top, width, height, caption=None, sub=None):
    """Image inscrite dans une boite (ratio conserve, centree), legende optionnelle dessous."""
    cap_h = (0.26 if caption else 0) + (0.22 if sub else 0)
    iw, ih = fit_picture(path, width, height - cap_h)
    _picture(slide, path, left + (width - iw) / 2.0, top + (height - cap_h - ih) / 2.0, w=iw)
    y = top + height - cap_h
    if caption:
        _text(slide, left, y + 0.03, width, 0.22, caption, size=10, bold=True, color=NAVY, align="c",
              name="legende image")
        y += 0.24
    if sub:
        _text(slide, left, y, width, 0.20, sub, size=9, color=GREY, align="c", name="legende image")
    _reg(slide, "image", left, top, width, height)
    return top + height


def add_image_text(slide, top, image, blocks, image_side="left", bottom=None, caption=None,
                   sub=None, image_share=0.46):
    """Image (photo, carte, schema) sur une moitie, blocs de texte labellises sur l'autre.
    blocks = [(label, texte), ...]."""
    bottom = bottom or content_bottom()
    h = bottom - top
    iw = CONTENT_W * image_share
    tw = CONTENT_W - iw - 0.25
    ix = MARGIN if image_side == "left" else MARGIN + tw + 0.25
    tx = MARGIN + iw + 0.25 if image_side == "left" else MARGIN
    add_image(slide, image, ix, top, iw, h, caption, sub)
    need = sum(callout_height(l, t, tw) for l, t in blocks)
    gap = min(0.3, max(0.1, (h - need) / max(1, len(blocks) - 1))) if len(blocks) > 1 else 0
    y = top + max(0, (h - need - gap * (len(blocks) - 1)) / 2.0)
    for label, text in blocks:
        y = add_callout(slide, y, label, text, left=tx, width=tw) + gap
    return bottom


# --------------------------------------------------------------------------- LAYOUT 5 : flux
def add_flow(slide, top, steps, highlight_last=True, left=MARGIN, width=CONTENT_W, max_box=2.6):
    """Chaine de 3 a 5 blocs relies par des fleches. steps = [dict(title, detail, fill)].
    `fill` (GREEN, MAROON, NAVY) colore un bloc ; sinon le dernier est mis en avant."""
    n = len(steps)
    gap = 0.29
    bw = min(max_box, (width - gap * (n - 1)) / n)
    total = bw * n + gap * (n - 1)
    x0 = left + (width - total) / 2.0
    h = 1.0
    for st in steps:
        need = 0.10 + count_lines(st["title"].upper(), T["label"], bw - 0.14, True) * line_height(T["label"]) + \
            0.10 + count_lines(st.get("detail", ""), T["small"], bw - 0.18) * line_height(T["small"]) + 0.14
        h = max(h, need)
    for i, st in enumerate(steps):
        x = x0 + i * (bw + gap)
        fill = st.get("fill")
        if fill is None and highlight_last and i == n - 1:
            fill = GREEN
        dark = fill is not None
        _rect(slide, x, top, bw, h, fill=fill or CARD_BG, line=fill or NAVY)
        th = count_lines(st["title"].upper(), T["label"], bw - 0.14, True) * line_height(T["label"]) + 0.08
        _text(slide, x + 0.07, top + 0.08, bw - 0.14, th, st["title"].upper(), size=T["label"],
              bold=True, color=WHITE if dark else GREEN, align="c", name="flux titre")
        _text(slide, x + 0.09, top + 0.12 + th, bw - 0.18, h - th - 0.20, st.get("detail", ""),
              size=T["small"], color=WHITE if dark else NAVY, align="c", anchor="t", name="flux detail")
        if i < n - 1:
            _arrow(slide, x + bw + 0.02, top + h / 2.0 - 0.12, gap - 0.04, 0.24)
    _reg(slide, "flux", x0, top, total, h)
    return top + h


# --------------------------------------------------------------------------- LAYOUT 6 : tableau
def _cell_border(cell, color=RULE, width_pt=0.75):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(qn(tag)):
            tcPr.remove(old)
        ln = etree.SubElement(tcPr, qn(tag), w=str(int(width_pt * 12700)), cap="flat", cmpd="sng",
                              algn="ctr")
        fill = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(fill, qn("a:srgbClr"), val=color)
        etree.SubElement(ln, qn("a:prstDash"), val="solid")
    # l'ordre du schema impose les bordures avant le remplissage
    for tag in ("a:lnB", "a:lnT", "a:lnR", "a:lnL"):
        el = tcPr.find(qn(tag))
        tcPr.remove(el)
        tcPr.insert(0, el)


def add_table(slide, top, headers, rows, col_widths=None, highlight=(), left=None, width=None,
              size=None, center_cols=()):
    """Tableau natif. headers = [..] ; rows = [[..], ..] (max 5 colonnes x 6 lignes) ;
    col_widths en pouces (sinon egales) ; highlight = indices des lignes mises en avant ;
    center_cols = indices des colonnes centrees. Hauteurs de ligne calculees sur le texte."""
    size = size or T["table"]
    ncol = len(headers)
    if col_widths is None:
        width = width or CONTENT_W
        col_widths = [width / ncol] * ncol
    width = sum(col_widths)
    left = MARGIN + (CONTENT_W - width) / 2.0 if left is None else left
    heights = [0.42]
    for r in rows:
        lines = max(count_lines(str(c), size, col_widths[j] - 0.16) for j, c in enumerate(r))
        heights.append(max(0.40, lines * line_height(size) + 0.22))
    gf = slide.shapes.add_table(len(rows) + 1, ncol, Inches(left), Inches(top), Inches(width),
                                Inches(sum(heights)))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for attr in ("bandRow", "firstRow"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"      # « Aucun style, aucune grille »
    for j, wd in enumerate(col_widths):
        tbl.columns[j].width = Inches(wd)
    for i, hh in enumerate(heights):
        tbl.rows[i].height = Inches(hh)
    for i in range(len(rows) + 1):
        for j in range(ncol):
            cell = tbl.cell(i, j)
            head = (i == 0)
            hl = (i - 1) in highlight
            val = headers[j] if head else str(rows[i - 1][j])
            cell.fill.solid()
            cell.fill.fore_color.rgb = _rgb(GREEN if head else (GOLD_BG if hl else
                                                                 (WHITE if i % 2 else CARD_BG)))
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            lines = val.split("\n")
            for k, ln in enumerate(lines):
                p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.CENTER if (head or j in center_cols) else PP_ALIGN.LEFT
                r = p.add_run()
                r.text = ln
                r.font.name = FONT
                r.font.size = Pt(T["table_head"] if head else size)
                r.font.bold = head or hl
                r.font.color.rgb = _rgb(WHITE if head else NAVY)
            _cell_border(cell)
    _reg(slide, "tableau", left, top, width, sum(heights))
    return top + sum(heights)


# --------------------------------------------------------------------------- LAYOUT 7 : barres
def add_bars(slide, top, groups, series=("Avant", "Après"), colors=(MAROON, GREEN),
             common_scale=True, left=MARGIN, width=CONTENT_W, label_w=1.9, value_w=3.0):
    """Paires de barres horizontales. groups = [dict(label, a=(valeur, texte), b=(valeur, texte))].
    common_scale=True : meme unite, echelle commune a tout le graphique.
    common_scale=False : unites differentes, chaque paire est normalisee sur son propre maximum."""
    bar_h, pair_gap, group_gap = 0.30, 0.08, 0.22
    x0 = left + label_w
    max_w = width - label_w - value_w
    lx = x0
    for name, col in zip(series, colors):
        _text(slide, lx, top, text_width(name.upper(), 10, True) + 0.1, 0.28, name.upper(), size=10,
              bold=True, color=col, check=False)
        lx += text_width(name.upper(), 10, True) + 0.35
    y = top + 0.36
    gmax = max(max(g["a"][0], g["b"][0]) for g in groups) or 1
    for g in groups:
        ref = gmax if common_scale else (max(g["a"][0], g["b"][0]) or 1)
        _text(slide, left, y, label_w - 0.1, bar_h, g["label"], size=11, bold=True, color=NAVY,
              name="barres label")
        for k, key in enumerate(("a", "b")):
            val, txt = g[key]
            bw = max(0.12, max_w * val / float(ref))
            yy = y + k * (bar_h + pair_gap)
            _rect(slide, x0, yy, bw, bar_h, fill=colors[k], line=colors[k], rounded=False)
            _text(slide, x0 + bw + 0.10, yy, value_w - 0.1, bar_h, txt, size=10, color=colors[k],
                  name="barres valeur")
        y += 2 * bar_h + pair_gap + group_gap
    bottom = y - group_gap
    _reg(slide, "barres", left, top, width, bottom - top)
    return bottom


# --------------------------------------------------------------------------- audit geometrique
_LINK = re.compile(r"(?:→\s*)?(?:slide|diapositive|diapo)\s+(\d+)", re.I)
_WORK = re.compile(r"\b(TODO|lorem|ipsum|à sourcer|a sourcer|à vérifier|\[insert|xxx+)\b", re.I)
_INDEX = re.compile(r"\((A|B|C|D)\)")


def _slide_texts(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    out.append(c.text_frame.text)
    return out


def audit(prs, max_content_slides=15, verbose=True):
    """Controle avant rendu. Renvoie une liste de messages ; liste vide = rien a signaler.
    Ne remplace pas la relecture des images : il attrape ce qui se calcule."""
    issues = []
    slides = list(prs.slides)
    n_content = 0
    for num, s in enumerate(slides, 1):
        m = _META.get(s.slide_id, {})
        kind = m.get("kind", "content")
        tag = "slide %d (%s)" % (num, m.get("title", "?"))
        if kind == "content":
            n_content += 1
            if not m.get("banner_ok", True):
                issues.append("%s : titre de bandeau trop long (deborde) - le raccourcir" % tag)
            if not m.get("sowhat") and not m.get("no_sowhat"):
                issues.append("%s : pas de box « So What ? » (attendue sauf synthese finale)" % tag)
            if not m.get("source") and not m.get("no_source"):
                issues.append("%s : pas de ligne de source" % tag)
            elif m.get("source"):
                for part in [p for p in m["source"].split(";") if p.strip()]:
                    if not _INDEX.search(part):
                        issues.append("%s : source sans indice (A)-(D) : %s" % (tag, part.strip()[:50]))
                if re.search(r"wikipedia", m["source"], re.I):
                    issues.append("%s : Wikipedia en source affichee - remonter a la source primaire" % tag)
        if kind in ("content", "plan", "title") and not m.get("notes"):
            issues.append("%s : notes du presentateur absentes" % tag)
        # blocs : dans la zone utile, sans chevauchement
        blocks = _REG.get(s.slide_id, [])
        for name, x, y, w, h in blocks:
            if x < -0.01 or x + w > SLIDE_W + 0.01:
                issues.append("%s : bloc « %s » sort de la diapositive en largeur" % (tag, name))
            if kind == "content" and y < BAND_H + 0.05:
                issues.append("%s : bloc « %s » chevauche le bandeau" % (tag, name))
            limit = Y_SOURCE if m.get("source") else Y_FOOTER
            if y + h > limit + 0.01:
                issues.append("%s : bloc « %s » descend a %.2f in, au-dela de %.2f (source / pied de page)"
                              % (tag, name, y + h, limit))
        for i in range(len(blocks)):
            for j in range(i + 1, len(blocks)):
                a, b = blocks[i], blocks[j]
                ox = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
                oy = min(a[2] + a[4], b[2] + b[4]) - max(a[2], b[2])
                if ox > 0.02 and oy > 0.02:
                    issues.append("%s : chevauchement « %s » / « %s » (%.2f in en hauteur)"
                                  % (tag, a[0], b[0], oy))
                elif ox > 0.02 and -0.06 < oy <= 0.02:
                    issues.append("%s : blocs « %s » et « %s » colles (moins de 0,06 in)" % (tag, a[0], b[0]))
        if kind == "content":
            content = [b for b in blocks if b[0] not in ("so what", "sous-titre")]
            sw = [b for b in blocks if b[0] == "so what"]
            if content:
                low = max(b[2] + b[4] for b in content)
                floor = sw[0][2] if sw else (Y_SOURCE if m.get("source") else Y_FOOTER)
                if floor - low > 1.0:
                    issues.append("%s : %.2f in de vide sous le contenu - agrandir un bloc, aerer ou "
                                  "ajouter un element" % (tag, floor - low))
        # textes : la hauteur estimee tient dans la zone
        for name, x, y, w, h, est in _TEXTS.get(s.slide_id, []):
            if est > h * 1.04 + 0.03:
                issues.append("%s : texte « %s » trop long pour sa zone (%.2f in pour %.2f)"
                              % (tag, name, est, h))
        # notes de travail et renvois internes
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        for txt in _slide_texts(s):
            if _WORK.search(txt):
                issues.append("%s : note de travail visible sur la diapositive : %s" % (tag, txt[:60]))
        for txt in _slide_texts(s) + [notes]:
            for mm in _LINK.finditer(txt):
                tgt = int(mm.group(1))
                if tgt < 1 or tgt > len(slides):
                    issues.append("%s : renvoi vers la slide %d qui n'existe pas" % (tag, tgt))
                else:
                    tt = _META.get(slides[tgt - 1].slide_id, {}).get("title", "?")
                    issues.append("%s : renvoi « slide %d » -> verifier qu'il vise bien « %s »"
                                  % (tag, tgt, tt))
    if n_content > max_content_slides:
        issues.append("%d slides de contenu : au-dela de %d pour 20 minutes - consolider"
                      % (n_content, max_content_slides))
    if verbose:
        print("AUDIT : %d point(s)" % len(issues))
        for it in issues:
            print("  -", it)
    return issues


def no_sowhat(slide):
    """Declare une diapositive volontairement sans « So What ? » (synthese finale)."""
    _meta(slide)["no_sowhat"] = True


def no_source(slide):
    """Declare une diapositive sans fait a sourcer (plan, synthese sans donnee nouvelle)."""
    _meta(slide)["no_source"] = True
