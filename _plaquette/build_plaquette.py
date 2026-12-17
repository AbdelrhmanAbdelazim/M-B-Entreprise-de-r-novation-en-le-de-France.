#!/usr/bin/env python3
"""M&B Rénovation — plaquette de présentation (2 pages A4).

Source de la plaquette publiée à /plaquette.pdf sur maison-mb.fr.
Règles propriétaire (2026-12-18) :
- Zone d'intervention : toute l'Île-de-France (75, 77, 78, 91, 92, 93, 94, 95).
  L'adresse 6 place Henri Frenay, 75012 Paris est le siège uniquement.
- Dépannage 24h/24 7j/7.
- Assurance : uniquement la phrase exacte
  « Assurance décennale et garanties professionnelles. »
  Aucune autre formulation d'assurance dans le document.
- Aucune section supprimée par rapport à la version précédente.

Usage : python3 build_plaquette.py [sortie.pdf]
Dépendance : reportlab. Images : dossier assets/ à côté de ce script
(ou imgs/ en local) ; à défaut, extraction automatique depuis le
plaquette.pdf actuel du dépôt (pdfimages, poppler). Polices Type1
intégrées Times/Helvetica (PDF 100 % ASCII).
"""
import os
import subprocess
import sys

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

W, H = A4
NAVY = HexColor("#0B1526")
GOLD = HexColor("#C9A24B")
CREAM = HexColor("#F7F2E9")
GREY = HexColor("#5A5A5A")
DARK = HexColor("#1A1A1A")
MARGIN = 42
CONTENT_W = W - 2 * MARGIN

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
if not os.path.isdir(ASSETS):
    ASSETS = os.path.join(HERE, "imgs")


# Polices Type1 intégrées (Times/Helvetica) : aucun fichier de police embarqué,
# le PDF reste en ASCII pur (flux images en ASCII85), donc transmissible tel quel.
F = {
    "Serif-Bold": "Times-Bold",
    "Serif-Italic": "Times-Italic",
    "Sans": "Helvetica",
    "Sans-Bold": "Helvetica-Bold",
}


def ensure_assets():
    if os.path.exists(os.path.join(ASSETS, "img-000.jpg")):
        return
    for candidate in (
        os.path.join(HERE, "..", "plaquette.pdf"),
        os.path.join(HERE, "plaquette.pdf"),
    ):
        if os.path.exists(candidate):
            os.makedirs(ASSETS, exist_ok=True)
            subprocess.run(
                ["pdfimages", "-j", candidate, os.path.join(ASSETS, "img")],
                check=True,
            )
            return
    raise SystemExit("Images introuvables : assets/ ou plaquette.pdf requis.")


def img(name):
    return ImageReader(os.path.join(ASSETS, name))


def header(c):
    c.setFillColor(NAVY)
    c.rect(0, H - 92, W, 92, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.setFont(F["Serif-Bold"], 27)
    c.drawCentredString(W / 2, H - 48, "M & B   R É N O V A T I O N")
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.line(W / 2 - 52, H - 58, W / 2 + 52, H - 58)
    c.setFillColor(white)
    c.setFont(F["Serif-Italic"], 11.5)
    c.drawCentredString(
        W / 2, H - 76,
        "Entreprise de rénovation tous corps d'état — toute l'Île-de-France",
    )


def footer(c, page):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, 30, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.setFont(F["Sans"], 9)
    c.drawCentredString(
        W / 2, 12,
        "07 53 30 65 59 (WhatsApp)   ·   abdel@maison-mb.fr   ·   www.maison-mb.fr",
    )
    c.setFont(F["Sans"], 7.5)
    c.drawRightString(W - 18, 12, f"{page}/2")


def section(c, y, title):
    c.setFillColor(NAVY)
    c.setFont(F["Serif-Bold"], 16)
    c.drawString(MARGIN, y, title)
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.line(MARGIN, y - 5, MARGIN + 34, y - 5)
    return y - 24


def wrap(c, text, font, size, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if c.stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def page1(c):
    header(c)
    y = H - 92 - 18
    hero_h = CONTENT_W * 482 / 1080 * 0.90
    c.drawImage(img("img-000.jpg"), MARGIN, y - hero_h, CONTENT_W, hero_h)
    y -= hero_h + 30

    y = section(c, y, "Qui sommes-nous")
    text = (
        "M&B Rénovation est une entreprise de rénovation intérieure créée en 2023, "
        "dont le siège est à Paris 12e (6 place Henri Frenay, 75012 Paris). "
        "Nous intervenons dans toute l'Île-de-France (75, 77, 78, 91, 92, 93, 94, 95), "
        "pour des particuliers comme pour des professionnels : architectes, "
        "maîtres d'œuvre, entreprises générales et agences immobilières. "
        "Nous pouvons intervenir en direct ou en sous-traitance, sur un lot précis "
        "ou sur l'ensemble du second œuvre."
    )
    c.setFillColor(DARK)
    c.setFont(F["Sans"], 10.3)
    for line in wrap(c, text, F["Sans"], 10.3, CONTENT_W):
        c.drawString(MARGIN, y, line)
        y -= 14.5
    y -= 8

    y = section(c, y, "Nos métiers")
    metiers = [
        ("Plâtrerie", "Cloisons, doublages, faux plafonds, bandes"),
        ("Électricité", "Réseaux, tableaux, appareillage, VMC, VDI"),
        ("Plomberie", "Réseaux d'eau, évacuations, sanitaires"),
        ("Carrelage & faïence", "Sols et murs, préparation des supports"),
        ("Peinture", "Murs, plafonds, boiseries, revêtements"),
        ("Sols souples & parquet", "Parquets collés ou flottants, ragréage"),
        ("Pose de placards", "Pose de placards et rayonnages"),
        ("Rénovation complète", "Coordination de tout le second œuvre"),
    ]
    col_w = CONTENT_W / 2 - 12
    for i in range(0, len(metiers), 2):
        for j in range(2):
            title, desc = metiers[i + j]
            x = MARGIN + j * (CONTENT_W / 2 + 6)
            c.setStrokeColor(GOLD)
            c.setLineWidth(2.4)
            c.line(x, y + 3, x, y - 20)
            c.setFillColor(NAVY)
            c.setFont(F["Sans-Bold"], 10.5)
            c.drawString(x + 9, y, title)
            c.setFillColor(GREY)
            c.setFont(F["Sans"], 9.3)
            c.drawString(x + 9, y - 14, desc)
        y -= 34
    y -= 12

    box_h = 118
    c.setFillColor(CREAM)
    c.rect(MARGIN, y - box_h + 22, CONTENT_W, box_h, stroke=0, fill=1)
    y = section(c, y, "Pourquoi travailler avec nous")
    bullets = [
        "Un seul interlocuteur, du démarrage aux finitions",
        "Chantier protégé et rendu propre",
        "Assurance décennale et garanties professionnelles.",
        "Avis clients Google : 5/5",
        "Dépannage 24h/24 7j/7, dans toute l'Île-de-France",
        "Devis gratuit et détaillé sous 48h",
        "Visite technique offerte",
    ]
    col_w = CONTENT_W / 2 - 14
    rows = [bullets[i:i + 2] for i in range(0, len(bullets), 2)]
    for row in rows:
        for j, bullet in enumerate(row):
            x = MARGIN + 10 + j * (CONTENT_W / 2)
            c.setFillColor(GOLD)
            c.setFont(F["Sans-Bold"], 9.5)
            c.drawString(x, y, "•")
            c.setFillColor(DARK)
            c.setFont(F["Sans"], 9.5)
            lines = wrap(c, bullet, F["Sans"], 9.5, col_w - 12)
            for k, line in enumerate(lines):
                c.drawString(x + 12, y - k * 12, line)
        y -= 19
    footer(c, 1)
    c.showPage()


def page2(c):
    header(c)
    y = H - 92 - 34
    y = section(c, y, "Quelques réalisations")
    captions = [
        "Tableau électrique refait",
        "Douche : faïence refaite",
        "Plafond de salle de bain",
        "Salle de bain : nouveau carrelage",
        "Crédence en faïence",
        "Peinture et parquet",
    ]
    gap = 12
    cell_w = (CONTENT_W - 2 * gap) / 3
    cell_h = cell_w * 367 / 360
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            x = MARGIN + col * (cell_w + gap)
            c.drawImage(
                img(f"img-{idx + 1:03d}.jpg"), x, y - cell_h, cell_w, cell_h
            )
            c.setFillColor(DARK)
            c.setFont(F["Serif-Italic"], 9.5)
            c.drawCentredString(x + cell_w / 2, y - cell_h - 15, captions[idx])
        y -= cell_h + 34
    c.setFillColor(GREY)
    c.setFont(F["Sans"], 9.5)
    c.drawString(MARGIN, y - 2, "Plus de photos : www.maison-mb.fr/realisations/")
    y -= 30

    y = section(c, y, "Informations administratives")
    rows = [
        ("Raison sociale", "MOHAMED ABDELRAHMAN (EI) — nom commercial M&B Rénovation"),
        ("SIRET", "923 102 412 00015 — APE 4399C"),
        ("Adresse (siège)", "6 place Henri Frenay, 75012 Paris"),
        ("Zone d'intervention", "Toute l'Île-de-France (75, 77, 78, 91, 92, 93, 94, 95)"),
        ("N° TVA intracom.", "FR25923102412"),
        ("Assurance", "Assurance décennale et garanties professionnelles."),
        ("Documents", "Documents administratifs transmis sur demande"),
    ]
    for label, value in rows:
        c.setFillColor(NAVY)
        c.setFont(F["Sans-Bold"], 9.8)
        c.drawString(MARGIN, y, label)
        c.setFillColor(DARK)
        c.setFont(F["Sans"], 9.8)
        c.drawString(MARGIN + 138, y, value)
        y -= 17
    y -= 14

    c.setFillColor(NAVY)
    c.rect(MARGIN, y - 52, CONTENT_W, 62, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.setFont(F["Serif-Bold"], 15)
    c.drawCentredString(W / 2, y - 14, "Parlons de votre prochain chantier")
    c.setFillColor(white)
    c.setFont(F["Sans"], 10.5)
    c.drawCentredString(
        W / 2, y - 36,
        "Abdelrahman, gérant  ·  07 53 30 65 59 (WhatsApp)  ·  abdel@maison-mb.fr",
    )
    footer(c, 2)
    c.showPage()


def main():
    ensure_assets()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "plaquette.pdf")
    c = canvas.Canvas(out, pagesize=A4)
    c.setTitle("M&B Rénovation – Présentation")
    c.setAuthor("M&B Rénovation")
    page1(c)
    page2(c)
    c.save()
    # Remplacer le commentaire binaire d'en-tête par de l'ASCII (même longueur,
    # offsets inchangés) pour garder un fichier 100 % ASCII.
    with open(out, "r+b") as fh:
        head = fh.read(64)
        fh.seek(0)
        fh.write(bytes(b if b < 128 else 0x25 for b in head))
    print(out)


if __name__ == "__main__":
    main()
