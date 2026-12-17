# -*- coding: utf-8 -*-
"""
Contrôle d'un support fini : contrôles de contenu sur le fichier, et planches d'images.

    python controle.py support.pptx
        liste : textes de travail oubliés, sources sans indice, renvois « slide N », slides sans notes.

    python controle.py planches dossier_images
        assemble les images slide-NN.jpg du dossier en planches de 4 (planche-N.jpg).

Le rendu en images (soffice puis pdftoppm) se lance depuis le shell, comme décrit dans SKILL.md :
ce script ne lance aucun programme extérieur. Les images sont à regarder une par une : c'est la
seule façon de voir un débordement.
"""
import glob
import os
import re
import sys

from pptx import Presentation

WORK = re.compile(r"\b(TODO|lorem|ipsum|à sourcer|a sourcer|à vérifier|\[insert|xxx+)\b", re.I)
LINK = re.compile(r"(?:slide|diapositive|diapo)\s+(\d+)", re.I)
INDEX = re.compile(r"\((A|B|C|D)\)")


def planches(dossier):
    from PIL import Image
    images = sorted(glob.glob(os.path.join(dossier, "slide-*.jpg")))
    for old in glob.glob(os.path.join(dossier, "planche-*.jpg")):
        os.remove(old)
    for k in range(0, len(images), 4):
        ims = [Image.open(f) for f in images[k:k + 4]]
        w, h = ims[0].size
        w2, h2 = int(w * 0.68), int(h * 0.68)
        sheet = Image.new("RGB", (w2 * 2 + 8, h2 * 2 + 8), "white")
        for i, im in enumerate(ims):
            sheet.paste(im.resize((w2, h2)), ((i % 2) * (w2 + 8), (i // 2) * (h2 + 8)))
        sheet.save(os.path.join(dossier, "planche-%d.jpg" % (k // 4 + 1)), quality=82)
    return images


def texts(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    out.append(c.text_frame.text)
    return out


def check(pptx):
    prs = Presentation(pptx)
    slides = list(prs.slides)
    issues = []
    for n, s in enumerate(slides, 1):
        tt = texts(s)
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        for t in tt:
            if WORK.search(t):
                issues.append("slide %d : texte de travail visible : %s" % (n, t[:70]))
        for t in tt + [notes]:
            for m in LINK.finditer(t):
                k = int(m.group(1))
                state = "INEXISTANTE" if not 1 <= k <= len(slides) else "a verifier"
                issues.append("slide %d : renvoi vers la slide %d (%s)" % (n, k, state))
        src = [t for t in tt if INDEX.search(t) and len(t) < 400]
        is_content = any(t.lstrip().startswith("So What ?") for t in tt)
        if is_content and not src:
            issues.append("slide %d : aucune source avec indice (A)-(D)" % n)
        if 1 < n < len(slides) and not notes.strip():
            issues.append("slide %d : notes du presentateur vides" % n)
    return len(slides), issues


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "planches":
        if len(sys.argv) < 3:
            sys.exit(__doc__)
        imgs = planches(sys.argv[2])
        print("%d image(s) assemblée(s) en planches dans %s" % (len(imgs), sys.argv[2]))
    else:
        n, issues = check(sys.argv[1])
        print("%d diapositives" % n)
        print("CONTENU : %d point(s)" % len(issues))
        for it in issues:
            print("  -", it)
