# Format des sauvegardes JSON

Version 3 (`formatVersion: 3`).

```json
{
  "app": "ForaCalc",
  "formatVersion": 3,
  "kind": "sauvegarde",
  "exportedAt": "2026-11-13T10:00:00.000Z",
  "count": 1,
  "fiches": [ { ... } ]
}
```

- `kind` : `sauvegarde` (toutes les fiches) ou `fiche` (une fiche).
- `fiches` : tableau d'objets fiche.

## Champs d'une fiche

| Champ | Type | Description |
|---|---|---|
| `id` | texte | identifiant local |
| `village`, `commune`, `cercle`, `region` | texte | localisation (lieu-dit = village) |
| `codeForage` | texte | code forage (implantation) |
| `date`, `dateFinForage` | AAAA-MM-JJ | date de la fiche, date de fin de forage |
| `gpsLat`, `gpsLon`, `gpsFormat` | nombre, nombre, texte | coordonnées WGS84 |
| `altitude` | nombre | altitude du terrain (m) |
| `bailleur`, `maitreOuvrage`, `entreprise`, `controleur`, `projet` | texte | acteurs du chantier |
| `profRecouvrement`, `profondeur`, `niveauStatique`, `profPompe` | nombre | profondeurs (m) |
| `debitForation`, `debitDeveloppement`, `debitFin` | nombre | débits (m³/h) |
| `layers` | tableau | coupe : `{debut, fin, nature, age}` |
| `diametres` | tableau | `{debut, fin, diametre, methode}` |
| `venues` | tableau | `{profondeur, debit}` |
| `tubages` | tableau | `{debut, fin, type, diametre, materiau, multiple, diametre2, materiau2, ouverture}` |
| `annulaires` | tableau | `{debut, fin, materiau}` |
| `centreurs` | tableau | `{profondeur, ...}` |
| `ph`, `temperature`, `turbidite`, `conductivite`, `nitrates`, `bacterio` | nombre / texte | analyse d'eau |
| `logo1`, `logo2` | texte | logos des partenaires (image encodée) |
| `sync` | booléen | fiche marquée comme transmise |

Les fiches anciennes ne contiennent pas tous ces champs : l'import les complète avec des valeurs vides.
