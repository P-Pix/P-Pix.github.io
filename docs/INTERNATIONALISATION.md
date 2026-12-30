# Internationalisation — V12 FINAL

Date : 29 décembre 2026. Référence : `Portfolio_Guillaume_Lemonnier_V12.zip`, SHA-256 `806412b7e7b0376b04050284c4568b5e5eef925a83b8fe1c667a1358cf49c90d`. La copie V12(1) avait le même SHA-256. Aucune modification du ZIP original. V13, V14 et V15 n'ont pas été réalisées ; la branche reprend V12 → V13 → V14 → V15 → V16.

## Audit de référence et travaux

- Archive décodable sans erreur CRC ; 127 fichiers, 35 pages françaises et 14 pages anglaises. Les 14 dernières étaient des synthèses, sans l'intégralité des études, des visuels ni des compositions des pages FR.
- L'accueil anglais, le catalogue, les études pro/personnelles, parcours et contact avaient des liens renvoyant aux contenus FR. Les pages du projet professionnel, du jeu et du réseau neuronal n'avaient pas de correspondant EN direct.
- Le sélecteur V12 était un lien EN « overview » ; il ne conservait pas systématiquement les paramètres et ancres, et manquait sur certaines pages. Les textes de l'interface et les états des trois scripts de démo restaient français.
- Trois PDF FR présents (C++/Linux, Full Stack et ancien CV doctoral). Aucun PDF EN. Les dates, cursus et coordonnées des deux CV de candidature sont les sources autorisées.
- Tests de référence exécutés avec Node v24.24.0 : 10 protocoles/files et deux moteurs de jeu réussis. Chromium était nommé dans PATH mais son binaire cible manquait ; pas de rendu de référence.

Travaux : traduire sans résumer les contenus et attributs de 17 pages, conserver leur DOM, relier les deux langues, mutualiser CSS/JS/WASM et ressources, localiser les messages des ateliers, produire deux PDF, ajouter tests et documenter les écarts. Les contenus professionnels restent les études anonymisées déjà publiables selon la source, sans code, capture ou donnée interne ajoutée. Pas de nouvelle vérification indépendante des dépôts natifs.

## Choix architectural

Deux ensembles HTML statiques : les chemins FR existants restent inchangés ; le chemin anglais ajoute le préfixe `en/`. Ce choix garantit le rendu des contenus sans JS, l'accès direct et le fonctionnement sur GitHub Pages sans routeur ni service de traduction. Une solution entièrement JS aurait réduit la duplication HTML mais rendu l'accès sans JS et l'indexation plus fragiles. Les textes HTML sont maintenus en deux exemplaires, pas de duplication des styles, moteurs, images ou vidéos. Les seules ressources supplémentaires de candidature sont les PDFs anglais.

Les chemins HTML sont relatifs. Les URL de canonical, hreflang, og:url et og:image sont absolues et reposent sur le domaine existant `https://p-pix.github.io/`. Pas de déploiement réel ; vérifier l'origine de production si elle change. Les deux accueils ont pour canonical `/` et `/en/` (les fichiers index.html restent accessibles). Les titres, descriptions et textes alternatifs des pages principales sont traduits. Le portrait existant sert d'image de partage. Pas de nouveaux mots-clés ni données professionnelles dans les métadonnées.

## Correspondances

| Français | Anglais |
|---|---|
| index.html | en/index.html |
| src/html/cv.html | en/src/html/cv.html |
| src/html/contact.html | en/src/html/contact.html |
| src/html/recherche-emploi.html | en/src/html/recherche-emploi.html |
| src/html/projets-professionnels.html | en/src/html/projets-professionnels.html |
| src/html/projets.html | en/src/html/projets.html |
| src/html/projet-telemetrie.html | en/src/html/projet-telemetrie.html |
| src/html/projet-mission-control.html | en/src/html/projet-mission-control.html |
| src/html/projet-binary-log.html | en/src/html/projet-binary-log.html |
| src/html/projet-driver-bus.html | en/src/html/projet-driver-bus.html |
| src/html/projet-embedded-driver.html | en/src/html/projet-embedded-driver.html |
| src/html/projet-scangui.html | en/src/html/projet-scangui.html |
| src/html/projet-tetris.html | en/src/html/projet-tetris.html |
| src/html/projet-neural.html | en/src/html/projet-neural.html |
| demos/index.html | en/demos/index.html |
| demos/tetris/index.html | en/demos/tetris/index.html |
| demos/neural/index.html | en/demos/neural/index.html |

52 HTML au total : 17 paires principales (34 pages) et 18 pages FR historiques hors périmètre principal. Les liens depuis EN vers les pages historiques et le README technique français portent une indication FR. Les extraits de vidéos originaux ne sont ni doublés ni altérés : les cas EN comportent une indication sur leur texte à l'écran potentiellement français. Les explications, résultats fournis et légendes HTML sont traduits. Les captures existantes et les commandes de protocole sont conservées.

Les pages anglaises reprennent les mêmes sections, titres, figures, commandes et identifiants que FR. Par exemple, le texte du main de l'étude télémétrie passe de 32 à 526 mots EN (comptage par espaces), celui de l'étude professionnelle de 45 à 356 ; ce sont des indicateurs de couverture, pas des objectifs rédactionnels. Les huit fiches personnelles ont des traductions détaillées. Certains noms, symboles, commandes et chemins restent identiques par nature.

## Sélecteur et textes dynamiques

La navigation contient un groupe FR / EN : langue active indiquée par `aria-current` et texte souligné ; lien de destination natif avec `lang` et `hreflang`. Le sélecteur est accessible sans script au niveau de la correspondance de page, y compris via URL directe. Avec JS, `src/js/script.js` transporte la chaîne de requête et le fragment courant (ex. `?demo=bus#lab-content`), y compris après un changement de filtre ou de panneau. Sans JS le lien conserve la page mais pas la requête/fragment courant : limitation inhérente au lien statique. La préférence est exprimée par l'URL et propagée dans les liens ; pas de redirection automatique ni stockage local ajouté.

Les scripts communs choisissent la langue à partir de `document.documentElement.lang`. Les appels `tr(fr, en)` associent deux variantes d'une chaîne ; ils ne changent ni les commandes, ni les valeurs techniques, ni les identifiants. `src/js/script.js` traite le menu, le compteur du catalogue, le presse-papiers et le sélecteur. Les trois scripts de démo localisent l'interface, les retours, diagnostics lisibles, messages d'état et erreurs ; les nombres sont adaptés lorsque pertinent. Les messages techniques bruts d'une erreur native du navigateur peuvent rester dans la langue du navigateur.

| Atelier | Texte dynamique | Moteur conservé |
|---|---|---|
| Télémétrie | validation, CRC, rejet et diagnostic | labs.wasm |
| Mission Control | état de session, aide et erreurs, réponses protocolaires inchangées | labs.wasm |
| Binary Log | occupation, refus et consommation FIFO | labs.wasm |
| Bus LHBD | validation et comparaison CRC | labs.wasm |
| Capteurs EDDS | validation, CRC et commande | labs.wasm |
| ScanGUI | données de démonstration fictives traduites, recherche, modes et résultat vide | JavaScript (maquette) |
| Tetris | pause, reprise, IA, chargement, erreur, état de jeu | tetris.wasm |
| Neural | architecture, entraînement, ajout de point, perte, précision, Canvas et erreur | neural.wasm |

Les chemins des trois modules sont calculés relativement à l'URL de leur **script partagé** (et non de la page), ce qui évite de copier les moteurs sous `en/`. Les 7 ateliers WASM partagent 3 binaires. Sources, scripts de compilation et binaires sont identiques à V12 ; pas de recompilation nécessaire. Les jeux restent les moteurs existants, sans nouvelle logique de jeu introduite.

## CV

| Cible | FR | EN |
|---|---|---|
| C++ / Linux | assets/pdf/cv-cpp-linux.pdf | assets/pdf/cv-cpp-linux-en.pdf |
| Full Stack | assets/pdf/cv-fullstack.pdf | assets/pdf/cv-fullstack-en.pdf |

Les nouveaux CV anglais reprennent les faits du PDF FR correspondant : même employeur, périodes, intitulé traduit sans promotion de rôle, diplômes et coordonnées. Les domaines techniques et la distinction pro/personnel sont conservés. Les deux PDF EN sont textuels, sur une page A4, avec liens vers le portfolio, GitHub, LinkedIn et contact ; trois liens de cas sont repris dans le CV C++ (vers EN). La langue de document EN est renseignée. Les trois PDF FR d'origine, dont `assets/pdf/cv.pdf` (doctorat), sont conservés octet pour octet. Les liens web EN ne seront actifs à leur adresse publique qu'au déploiement ; les cibles locales ont été vérifiées. Pas de validation PDF/UA ni de test au lecteur d'écran.

## Maintenance

1. Modifier la page FR et son équivalent EN, sans changer les identifiants existants. Traduire les textes, attributs alt, aria-label, title, placeholder et les métadonnées ; conserver les symboles et commandes. Si un lien cible du contenu historique FR, l'indiquer explicitement.
2. Pour une nouvelle paire, ajouter le fichier EN sous le même chemin relatif, mettre des liens relatifs adaptés, canonical, hreflang réciproques, og:locale et le groupe de liens FR/EN. Garder les ressources dans les dossiers partagés.
3. Pour un texte JS, utiliser `tr('texte FR','English text')` dans le script concerné. Préserver les valeurs des formulaires, commandes, paramètres `demo`, `filtre`, ancres et signatures WASM. Ne pas modifier le moteur pour une traduction.
4. Si les CV évoluent, mettre à jour les deux versions de la cible à partir de faits validés. Contrôler dates, droits de publication, texte extractible, liens et rendu.
5. Contrôler les chemins et les 17 paires avec les tests. À partir de la racine : `python3 tests/check-i18n.py` (lxml requis pour les tests seulement) puis `node demos/tests/verify-i18n.mjs`, `node demos/tests/verify.mjs`, `node demos/tests/verify-games.mjs`. Servir le répertoire par `python3 -m http.server 8000` pour les essais manuels.

Les mécanismes linguistiques sont conçus en référence aux critères RGAA 4.1 (langue de page, pertinence de la langue, changement de langue, intitulé des liens) : https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/ . Cette revue ne vaut pas audit RGAA.

## Qualification et limites

- **VALIDÉ** : intégrité du ZIP source, correspondances et ancres des paires, 1180 références locales et 235 fragments contrôlés dans 52 HTML sans défaut détecté ; 10 tests protocoles/files et 2 moteurs de jeu.
- **VALIDÉ (harnais Node, pas navigateur)** : huit ateliers dans chacune des deux langues, trois chemins d'erreur de chargement dans chaque langue, changement de langue avec requête et fragment. Le test utilise les véritables WASM et scripts, les valeurs des contrôles provenant du HTML. Le DOM et Canvas sont simulés ; aucun rendu ou événement clavier/tactile réel n'est prouvé.
- **VALIDÉ** : nouveaux PDF, une page chacun, texte extrait, liens inspectés, rendu graphique inspecté avec PyMuPDF ; quatre CV de candidature présents. Contrôle binaire des anciens moteurs, sources, PDF et visuels.
- **ANALYSÉ STATIQUEMENT** : traduction des pages principales et des attributs, préservation de structure, partage des feuilles de style et ressources ; pas de revue par un traducteur externe.
- **BLOQUÉ** : Playwright ne peut pas lancer Chromium (`/usr/lib/chromium/chromium` absent). Aucun screenshot web, aucun test du rendu, du focus réel, de navigation sans JS dans navigateur ou de la compatibilité effective sur GitHub Pages.
- **À VÉRIFIER** : extraits multimédias non localisés, pages d'archives FR signalées, disponibilité distante des liens externes, i18n visuelle à toutes les tailles, qualité linguistique indépendante, autorisation de publication des cas pro. V13 responsive, V14 accessibilité et V15 performance/SEO/sécurité restent entièrement non qualifiées. V16 ne doit pas précéder ces incréments.

## Inventaire de livraison

127 fichiers de référence ; aucun fichier supprimé ; 8 ajoutés, 41 modifiés.

### Ajoutés
- `assets/pdf/cv-cpp-linux-en.pdf`
- `assets/pdf/cv-fullstack-en.pdf`
- `demos/tests/verify-i18n.mjs`
- `docs/INTERNATIONALISATION.md`
- `en/demos/neural/index.html`
- `en/demos/tetris/index.html`
- `en/src/html/recherche-emploi.html`
- `tests/check-i18n.py`

### Modifiés
- `CHANGELOG.md`
- `README.md`
- `demos/assets/labs.js`
- `demos/index.html`
- `demos/neural/index.html`
- `demos/neural/neural.js`
- `demos/tetris/index.html`
- `demos/tetris/tetris.js`
- `docs/QUALIFICATION.md`
- `docs/SUITE.md`
- `docs/TESTS.md`
- `en/demos/index.html`
- `en/index.html`
- `en/src/html/contact.html`
- `en/src/html/cv.html`
- `en/src/html/projet-binary-log.html`
- `en/src/html/projet-driver-bus.html`
- `en/src/html/projet-embedded-driver.html`
- `en/src/html/projet-mission-control.html`
- `en/src/html/projet-neural.html`
- `en/src/html/projet-scangui.html`
- `en/src/html/projet-telemetrie.html`
- `en/src/html/projet-tetris.html`
- `en/src/html/projets-professionnels.html`
- `en/src/html/projets.html`
- `index.html`
- `src/css/style.css`
- `src/html/contact.html`
- `src/html/cv.html`
- `src/html/projet-binary-log.html`
- `src/html/projet-driver-bus.html`
- `src/html/projet-embedded-driver.html`
- `src/html/projet-mission-control.html`
- `src/html/projet-neural.html`
- `src/html/projet-scangui.html`
- `src/html/projet-telemetrie.html`
- `src/html/projet-tetris.html`
- `src/html/projets-professionnels.html`
- `src/html/projets.html`
- `src/html/recherche-emploi.html`
- `src/js/script.js`

## V13.1
Paire supplémentaire : `src/html/orchestration-ia.html` ↔ `en/src/html/orchestration-ia.html`. Les deux contenus détaillent la méthode de coordination du développement avec des agents IA. Les ancres, métadonnées, liens du sélecteur et accès depuis accueil et parcours sont équivalents. Le périmètre principal comporte désormais 18 paires ; les réserves de V12 FINAL demeurent.

## V16.1
Les 18 paires ont été rendues dans Qt/Chrome 83 et les huit scénarios par langue rejoués après corrections techniques. Les deux menus préservent paramètres et fragment ; ne vaut pas qualification du clic de bascule native ni des historiques. Les quatre CV restent inchangés, dix destinations internes des annotations résolues.
