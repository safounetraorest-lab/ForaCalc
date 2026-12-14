"""Test de fumée : l'application se charge sans erreur et le rapport s'affiche.

Prérequis : pip install playwright && playwright install chromium
Usage : python tests/smoke_test.py
"""
import pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(__file__).resolve().parent.parent / "index.html"

FICHE = {
    "id": "f_test", "village": "Neko", "codeForage": "FOR-0142", "commune": "Neko",
    "cercle": "Kayes", "region": "Kayes", "date": "2026-10-01", "profondeur": "120",
    "niveauStatique": "18.5", "debitForation": "12", "debitDeveloppement": "9", "debitFin": "7.5",
    "layers": [{"debut": "0", "fin": "120", "nature": "Granite", "age": ""}],
    "diametres": [], "venues": [], "tubages": [], "annulaires": [], "centreurs": [], "sync": False,
}

def main():
    erreurs = []
    with sync_playwright() as p:
        navigateur = p.chromium.launch()
        page = navigateur.new_page(viewport={"width": 1280, "height": 900})
        page.on("pageerror", lambda e: erreurs.append(str(e)))
        page.goto(APP.as_uri())
        page.evaluate("(f) => localStorage.setItem('foracalc_fiches_v1', JSON.stringify([f]))", FICHE)
        page.reload()
        page.evaluate("navigate('report', 'f_test')")
        page.wait_for_timeout(400)
        assert "Coupe géologique" in page.inner_text(".report-doc") or "COUPE" in page.inner_text(".report-doc").upper()
        navigateur.close()
    assert not erreurs, erreurs
    print("OK : l'application se charge et le rapport s'affiche sans erreur.")

if __name__ == "__main__":
    main()
