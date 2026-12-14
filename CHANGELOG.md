# Changelog

## [Non publié]

### Ajouté
- Rapport imprimable : coupe géologique et plan d'équipement à la même échelle sur la dernière page, avec en-tête et pied de page.
- Débit de fin de forage (saisie, en-tête du rapport, export CSV).
- Import JSON : rejet motivé des fiches invalides, normalisation des anciennes sauvegardes.
- Export JSON versionné (`formatVersion`, `count`, `kind`).
- Hors sol : tubage dont le début est négatif, tracé au-dessus du terrain.
- Couleurs de lithologie et couleurs d'âge CGMW par période.
- Nommage des fichiers `AA-MM-JJ_CODE_VILLAGE`.

### Modifié
- Palette d'interface plus sobre (bleu acier, gris bleutés).
- Police du rapport imprimable : Arial, chiffres tabulaires.
- Validation à l'enregistrement et synchronisation honnête (export JSON, sans envoi serveur simulé).

### Corrigé
- Fiches importées : champs manquants complétés.
- Étiquettes de profondeur du plan coupées sur le bord gauche.
