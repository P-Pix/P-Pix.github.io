# Publication — décision V16

**NON QUALIFIÉ** (au sens du cahier des charges : les contrôles bloquants non exécutés subsistent). Les tests locaux autorisent la poursuite de recette, pas une déclaration de conformité ni un déploiement. Aucun déploiement effectué.

| Porte | Priorité | Action pour V16.1 | Attendu |
|---|---|---|---|
| Rendu / fonction | P0 | Chromium et Firefox réels : 36 pages à 8 tailles, menu, FR/EN, 8 ateliers dans deux langues, téléchargements, erreurs ; inspecter captures et console | Pas de défaillance bloquante ni débordement |
| Confidentialité | P0 | Auteur : confirmer publication des deux cas, portrait, CV (dont coordonnées), anciens fichiers et licences | Autorisation et données appropriées |
| Dépendances | P1 | Contrôler le CDN réel de Plotly 2.35.3 et avis actuels, valider carte, 4 graphiques, filtres/reset et indisponibilité ; examiner Leaflet | Pas de dépendance vulnérable connue non arbitrée ; version et intégrité qualifiées |
| CSP | P1 | Rejouer le test --csp et contrôler la console ; appliquer une meta seulement après validation | Démos WASM, clipboard, navigation préservés |
| Accessibilité | P1 | RGAA 4.1.2 + WCAG 2.2 AA, focus, contrastes effectifs, zoom, tactile, axe et lecteur d'écran ; PDF balisés si sources disponibles | Rapport par critère, réserves explicites |
| Performance et SEO | P1 | Lighthouse mobile/desktop (3 essais), LCP/CLS, INP terrain si données, partage LinkedIn et domaine cible | Mesures documentées, pas de promesses |
| Historique et preuves | P2 | Vérifier tous liens GitHub/LinkedIn, droits médias, natifs ; compléter benchmark et archives | Références et preuves vérifiables |

## Recette sur poste équipé

Depuis racine extraite, utiliser Python avec lxml, Pillow, PyMuPDF et Playwright pour les tests uniquement, Node, Chromium et Firefox. Aucun framework requis pour le site.
```sh
python3 -m http.server 8000
# Dans un autre terminal
python3 tests/verify-responsive.py --root . --output /tmp/v16-browser
python3 tests/verify-responsive.py --root . --output /tmp/v16-csp --csp
python3 tests/check-final.py /chemin/Portfolio_Guillaume_Lemonnier_V15.zip
```
Le runner Chromium vérifie un proxy de zoom, pas le zoom réel. Tester manuellement 125/150/200 % et reflow 400 % et Firefox. CSP est un en-tête de test, non un en-tête configuré chez GitHub Pages.

## Déploiement après autorisation seulement

Le ZIP intégral est une archive de développement ; **ne pas publier mécaniquement toute l'archive**. Les dossiers docs/ et tests/ contiennent des rapports et détails d'audit qui ne doivent pas être exposés gratuitement. Préparer une copie de publication séparée, sélectionner les fichiers nécessaires aux URL publiques (index, en, src, assets, demos, aaaa et données locales historiques, robots/sitemap/404/.nojekyll), exclure docs, tests, logs, fichiers temporaires ; vérifier si les sources de démo sont destinées au public. Conserver les liens historiques et vérifier les dépendances avant l'exclusion. Les anciens CV et pages sont présents dans l'archive intégrale ; noindex n'est pas une restriction d'accès : toute publication de données anciennes doit être explicitement revue. Ne pas supprimer de contenu sans arbitrage. Vérifier la copie de publication en HTTP et en navigateur. Publier sur l'origine héritée https://p-pix.github.io/ uniquement avec accord de l'auteur ; si domaine différent, modifier canonicals, hreflang, OG, sitemap, robots et vérifier 404 root-relative. Garder V15 comme référence privée de reprise, sans réintroduire sa dépendance Plotly vulnérable.

## V16.1 — décision actualisée : NON QUALIFIÉ

La porte du rendu progresse : 288 mesures exactes avant et après, captures réellement examinées, 16 scénarios DOM, 10 suites locales + contrôle complémentaire. Les résultats concernent Qt/Chrome 83, pas la recette récente multi-navigateurs. Priorités restantes :
1. P0 : obtenir l'autorisation explicite de l'auteur sur portrait, CV, cas métier et archives, et recette Chromium récent + Firefox, navigation native, tactile et audit de profondeur.
2. P1 : exécuter la CSP proposée sur navigateur récent ; trois moteurs FR/EN bloqués sur Chrome 83. Garder CSP inactive, ne pas introduire unsafe-eval.
3. P1 : CDN Plotly 2.35.3, tests des quatre graphiques et filtres, Leaflet et licences ; ne pas assimiler contrats stub à rendu.
4. P1 : axe/lecteur d'écran, contrastes exhaustifs et PDF accessibles, Lighthouse mobile/desktop et liens externes ; vérifier partage et indexation sur origine autorisée.
5. P2 : compléter benchmark visuel, médias originaux/anciens projets, droits et preuves natives.

Les captures contiennent des éléments du portfolio et de contact déjà fournis par l'auteur ; les conserver dans le ZIP de travail, jamais dans la copie publique. Aucune publication effectuée.


## V16.2 — NON QUALIFIÉ
Le verdict strict demeure : Firefox récent, clavier natif, tactile émulé, axe, Plotly réel et CSP Firefox réduisent les réserves, mais il manque Chromium récent, lecteur d'écran et RGAA/WCAG manuel exhaustif, PDF accessibles, Lighthouse, CDN Plotly effectif, tuiles/licences et autorisation propriétaire. Ne pas publier toute l'archive. Le script `python3 tests/check-publication.py /tmp/manifest.json` produit un inventaire candidat sans écrire ni déployer le site : 123 fichiers, 55 HTML, 1225 références locales, zéro manquante. Les fichiers d'audit et tests sont exclus ; anciens contenus et CV inclus à titre candidat, non autorisés par ce seul contrôle.
**Conditions de GO restantes** : accord explicite de l'auteur sur textes métier, médias et données personnelles/anciennes ressources ; Chromium récent avec contrôle complet CSP/lab/console et tactile réel ; traiter l'accès lecteur d'écran, PDF, contrôles axe incomplete, contrastes et zoom ; confirmer CDN et avis Leaflet et droits médias/données ; Lighthouse et URL externes non confirmées. La CSP n'est pas activée. La note 80/100 n'atteint pas l'objectif 90/100. Aucun déploiement.
