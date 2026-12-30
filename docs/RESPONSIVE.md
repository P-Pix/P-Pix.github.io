# Responsive design — V13

29 décembre 2026. Source : `Portfolio_Guillaume_Lemonnier_V12_FINAL.zip`, SHA-256 `ddbdbed2b3d9899e42e5391706da1b8c43458ec6175f2bffb9be3a3d7327aca8`. Copie distincte ; la source n'est pas remplacée. Périmètre : 17 paires principales (34 pages), six ateliers de protocoles/maquette et deux jeux par langue. Les 18 pages FR historiques restent présentes ; aucune refonte spécifique de leur design. Aucun changement de contenu professionnel, de traduction ou de CV.

## Analyse de la référence et corrections

| Défaut identifié par lecture du code V12 FINAL | Correction V13 | Portée / preuve |
|---|---|---|
| Le menu bascule à 900 px malgré six groupes de navigation et sélecteur. Les libellés EN peuvent occuper davantage de largeur. | Seuil de 1100 px partagé avec le script (desktop à partir de 1101 px) ; en-tête flexible, liens et FR/EN de 44 px, retour automatique à l'état fermé lors du changement de seuil. | CSS et script, toutes les pages utilisant la navigation commune. |
| Le menu ouvert dans un en-tête sticky peut masquer du contenu sur un écran peu haut. | En-tête en flux à 1100 px et moins, marges de défilement réduites ; menu sans JS toujours visible, liens natifs conservés. | Décision ergonomique réversible ; comportement réel sous navigateur à observer. |
| Les couches V6–V9 rebasculent certaines sections à des seuils différents (760 et 900). | Accueil et études pro passent en colonne à 900 px ; les compositions asymétriques restent au-dessus de ce seuil. Largeurs intrinsèques et marges ajustées. | CSS partagé, aucun gabarit nouveau ni duplication FR/EN. |
| Les titres, liens, CTA et mots techniques longs peuvent imposer leur largeur minimale au parent. | `min-width:0` sur les enfants concernés, retour à la ligne, largeurs maximales, titres et gouttières fluides, boutons sans nowrap. | Contrôle de code et règles de reflow, sans masquer le débordement global. |
| Portraits, figures, vidéos, diagrammes et commandes peuvent devenir trop étroits ; les flèches des diagrammes en colonnes ne restent pas toujours adaptées. | Largeurs maximales, hauteur proportionnée, portrait centré dans le flux mobile, diagrammes à une colonne sous les seuils existants, suppression de flèches orphelines sur petits écrans. | Les médias originaux sont inchangés. |
| Commandes de lab à 41 px ou moins, métriques à 0,55 rem à 760 px, navigation horizontalement défilante. | Champs texte et sélection à 1 rem et 44 px, boutons minimum 44 px, grille de formulaire et métriques adaptatives, liste visible des ateliers à une ou deux colonnes selon l'espace. | `demos/assets/editorial.css` partagé par les trois interfaces. |
| Trames hexadécimales coupées au milieu d'un octet par le retour à la ligne. | Monospace 0,875 rem, défilement **local** horizontal conservant les lignes, 6 trames et 18 blocs de commande focusables. | 24 zones dans les deux langues ; contrôle statique. Le défilement clavier réel reste à vérifier. |
| Plateau Tetris avant les statistiques, commandes tactiles en fin de barre latérale ; calque de fin calculé avec des marges fixes. | Commandes immédiatement sous le plateau dans le DOM (FR/EN), six boutons en grille, plateau proportionnel à l'espace et à la hauteur sur mobile, cadre relatif pour le calque. En paysage court (540–1100 px et hauteur ≤560 px), plateau et commandes côte à côte. | Les IDs, valeurs d'actions et scripts de jeu sont conservés. |
| Neural : carte et saisie X/Y étaient dans un conteneur flex horizontal. | Carte et saisie sur deux lignes en colonne ; champs et bouton flexibles, ratio carré et canevas de graphiques conservés, contrôles et métriques adaptatifs. | La conversion de coordonnées existante (`getBoundingClientRect`) reste inchangée. |
| Écran très peu haut : sidebar sticky potentiellement inaccessible. | Sidebar des ateliers non sticky sous 900 px ou si hauteur ≤850 px ; dans les autres cas, décalage cohérent avec l'en-tête. | Code CSS uniquement. |

Les points ci-dessus sont des constats **statiques**, pas des anomalies observées à l'écran. Les règles ajoutées prolongent les couches graphiques héritées en restant limitées aux contraintes de dimensions et de reflow. Pas de grille décorative ajoutée, pas de nouveau composant de navigation JS, aucun framework, police, média ou dépendance de production ajouté. Les couleurs pétrole et ivoire ainsi que les polices existantes demeurent inchangées.

## Matrice des résolutions

| Largeur CSS | Dispositions prévues (analyse du code) | Vérification navigateur |
|---:|---|---|
| 320 | Menu dépliable ; navigation en flux ; une colonne éditoriale ; lab compact ; boutons et commandes accessibles par reflow | BLOQUÉ |
| 375 | Même composition ; ateliers sur deux colonnes courtes ; plateau et touches proches | BLOQUÉ |
| 390 | Idem, métriques sous forme de lignes | BLOQUÉ |
| 768 | Menu dépliable ; compositions éditoriales en colonne ; lab en pleine largeur ; architecture pro verticale | BLOQUÉ |
| 1024 | Menu dépliable ; composition éditoriale asymétrique ; espaces et formulaires fluides | BLOQUÉ |
| 1280 | Navigation complète ; composition asymétrique ; largeur de lecture contrôlée | BLOQUÉ |
| 1440 | Même disposition, conteneur limité à 1240 px | BLOQUÉ |
| 1920 | Conteneur centré, pas d'étirement illimité | BLOQUÉ |

Portrait/paysage : règles prévues pour les écrans tactiles courts, sans modification des moteurs. Les 125 %, 150 % et 200 % de zoom navigateur n'ont pas été mesurés. Un contrôle de redistribution par réduction de viewport est prévu dans le test ; il ne remplace pas un véritable zoom navigateur ni un contrôle manuel.

## Tests reproductibles et preuve disponible

Avant/après : les quatre suites V12 passent (10 scénarios protocole/FIFO, 2 moteurs, 8 ateliers FR et 8 EN avec erreurs et sélecteurs, 52 HTML avec 1180 références locales / 235 fragments sans défaut). Les tests Node exécutent les binaires mais utilisent un DOM/Canvas simulé. `tests/check-responsive.py` vérifie 34 pages, le contrat viewport/menu/FR-EN, les 24 blocs techniques focusables, le placement des commandes Tetris et les dimensions natives du canvas Neural. Syntaxe JS vérifiée.

```sh
node demos/tests/verify.mjs
node demos/tests/verify-games.mjs
node demos/tests/verify-i18n.mjs
python3 tests/check-i18n.py
python3 tests/check-responsive.py
```

`tests/verify-responsive.py` est un test Playwright **optionnel** (installation de Playwright/Chromium sur le poste de qualification, aucune dépendance du site). Il sert les fichiers par HTTP local, parcourt les 34 pages et les six panneaux aux huit largeurs, contrôle la largeur réelle du document, le menu et la langue, les interactions des huit ateliers en portrait/paysage, les PDF HTTP, le menu sans JS et un proxy de reflow. Il prépare des captures représentatives avant/après, à examiner manuellement, et un JSON de résultats. L'installation des outils relève de la machine de test, pas du site.

```sh
# Exécuter depuis V13, après extraction de la V12 FINAL dans un dossier distinct.
python3 tests/verify-responsive.py --root /chemin/V12_FINAL --output /chemin/preuves-avant
python3 tests/verify-responsive.py --root . --output /chemin/preuves-apres
# Ajouter --chromium /chemin/chromium pour utiliser le navigateur système.
```

Tentatives réalisées avant et après avec `--chromium /usr/bin/chromium` : sortie 2 (BLOCKED), le lanceur échoue avec `/usr/lib/chromium/chromium: not found` (processus 127). Aucun viewport ni capture exécuté. Le script est vérifié syntaxiquement, mais ses scénarios E2E restent à exécuter. Son résultat ne doit pas être interprété comme une validation visuelle. Firefox indisponible. Pas de capture fabriquée. Les contrôles de rendu, tactile physique, focus réel, absence de chevauchement, zoom réel et compatibilité navigateurs restent ouverts.

## Conservation et suite

Tous les 135 fichiers d'origine sont présents. Les 35 fichiers protégés (ressources sous assets, moteur et scripts de build, scripts d'exécution des démonstrations) ont été comparés bit à bit : aucun changement. Les trois WASM, quatre sources C++ et cinq PDF (4 candidatures + 1 ancien) sont préservés. Toutes les URL, ancres, métadonnées et paramètres de scénario sont inchangés. Aucun déploiement. L'autorisation professionnelle, les médias non localisés, les 18 pages historiques FR et les liens externes conservent leurs réserves V12 FINAL.

**Statut V13 : livraison effective, qualification partielle.** Les tests Node et statiques sont validés ; rendu navigateur bloqué. La V14 pourra prendre pour base l'archive V13 avec cette réserve explicite ; reprendre les vérifications navigateur dès qu'un outil compatible est disponible, avant V16. La V14 traite l'accessibilité complète (WCAG/RGAA, contraste, focus, alternatives, PDF), la V15 la performance/SEO/sécurité puis la V16 la qualification finale. Aucun score responsive ni note /100 n'est attribué faute de mesure visuelle.

## V13.1 — paire éditoriale supplémentaire
La page d'orchestration IA réutilise les compositions et feuilles de style existantes, sans nouvelle règle CSS. Les tests statiques couvrent désormais 36 pages principales ; la page est ajoutée aux captures représentatives du script optionnel. Aucun nouveau contrôle de rendu réussi (Chromium inexécutable). Les résultats V13 ci-dessus restent historiques, les réserves demeurent.

## V16.1 — campagne réelle partielle
36 pages × 8 tailles 320/375/390/768/1024/1280/1440/1920, mesures documentElement.clientWidth et scrollWidth sur Qt/Chrome 83, 288 exactes avant/après (deux reprises de mesures désynchronisées). Le scrollbar du moteur diminue le clientWidth de 15 px à zoom 100 %. Aucun débordement global >1 px. Captures initiales et finales 390/1440 examinées ; centrage .shell corrigé, flex-gap ancien encore serré. 8 fenêtres paysage et 24 zoom 125/150/200 % avant correction, sans débordement global. Pas de vrai mobile, tactile, reflow 400 % ni Firefox/Chromium récent. Aucun verdict complet.


## V16.2
Firefox 153 : 288/288 contrôles de largeur de la matrice sur source V16.1, 36 pages distinctes. Les captures FF et les tests après corrections colorimétriques se trouvent dans preuves-v16_2. Tactile émulé avec événements isTrusted : menu, changement de langue, Tetris et Neural dans les deux langues, avec et sans CSP. Appareil physique, Chromium récent et zoom natif restent à qualifier. Les contrôles Qt antérieurs ne sont pas comptés une deuxième fois.
