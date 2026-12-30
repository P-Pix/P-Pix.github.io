# V5
- Audit initial et benchmark textuel de dix références.
- Nom complet affiché dans l'introduction et description des projets reformulée.
- Cahier des charges, qualification et feuille de route intégrés.
- Aucun changement des moteurs WASM ni des chemins existants.

- Complement V5 : contre-verification de quatre references, note normalisee avec couverture explicite, deux corrections lexicales sur accueil.

## V6 — Direction artistique
- Identité éditoriale : titres serif système, palette ivoire / vert pétrole, compositions asymétriques, portrait agrandi, sections ouvertes, décisions techniques en liste et technologies sans badges.
- CSS partagé uniquement ; contenus, chemins, CV, scripts et moteurs inchangés. Pages historiques et styles propres aux laboratoires conservés.
- Tests Node : 10/10 et 2/2. Chromium n'a pas produit de capture ; qualification visuelle ouverte.

## V7
- Accueil ramené de 1015 à 263 mots (texte du main, comptage par espaces).
- Quatre réalisations sélectionnées, architecture RH simplifiée, visuels existants, accès directs CV et réseaux.
- Styles limités à home-page ; ancres historiques conservées.

## V8 — Études de cas professionnelles
- Refonte de la page projets-professionnels : deux récits distincts, architecture générique et parcours de campagne, responsabilités et limites de publication.
- Styles limités à la page professionnelle. Accueil, CV, projets personnels et démonstrations inchangés.

## V9 — Projets personnels
- Catalogue éditorial et huit études de cas : diagrammes de principe, visuels existants, références techniques intégrées au fil de lecture.
- Distinction des adaptations web et des applications natives ; ScanGUI : extrait de tests, pas de capture GTK.
- Aucun changement des moteurs, de l'accueil, des CV ou des études professionnelles.


## V10
V10 : guides reproductibles pour huit ateliers, palette commune, repli explicite des jeux, ajout de points neuronal au clavier, graine Tetris fixe et suspension du rendu en pause.

## V11
- Nouveau CV Full Stack PDF, accès depuis accueil, parcours et contact.
- Titres et formulations éditoriales simplifiés ; anciennes ressources conservées.
- Simulation experte des parcours recruteurs dans docs/RECRUTEMENT.md.

## V12 — Internationalisation partielle
14 synthèses anglaises statiques, liens FR/EN et hreflang. Les études intégrales, interfaces interactives et CV anglais restent à traduire. Aucun moteur modifié.

## V12 FINAL — 29 décembre 2026
- Remplacement des 14 synthèses EN par les pages complètes ; création de trois correspondants supplémentaires (projet professionnel, Tetris et Neural Boundary Lab), soit 17 paires. Tous les chemins FR et EN précédents conservés.
- Traduction du contenu, de la navigation, des aides, des alternatives et métadonnées ; composition éditoriale héritée de V6–V11, CSS partagé. Les 18 pages historiques FR restent conservées ; les vidéos d'origine ne sont pas altérées.
- Sélecteur natif FR/EN et conservation de requête/fragment lorsque JS est disponible. Messages du menu, filtres, copie et des huit ateliers localisés ; chemins WASM corrigés pour les pages EN selon l'URL du script.
- Deux CV anglais textuels et rendus, C++/Linux et Full Stack. Les trois PDF FR restent inchangés.
- Tests Node moteurs avant/après, harnais JS/WASM FR/EN, contrôle statique liens et paires. Chromium non exécutable ; qualification visuelle/fonctionnelle navigateur ouverte.
- V13, V14 et V15 ont été reportées, aucune de leurs exigences n'est considérée validée. Reprise dans l'ordre V13 → V14 → V15 → V16 sur cette branche. Aucun déploiement.

## V13 — Responsive design (29 décembre 2026)
- Reprise depuis V12 FINAL, sans anticiper V14–V16.
- Menu à 1100 px, navigation FR/EN en flux mobile, cibles tactiles, reflow des compositions éditoriales, images et diagrammes ; palette existante conservée.
- Laboratoire : liste des ateliers visible, grilles adaptatives, trames à défilement local, champs et commandes agrandis. Tetris : commandes rapprochées du plateau dans les deux langues, disposition paysage et calque proportionné. Neural : carte et saisie en colonne.
- 24 zones techniques focusables, deux scripts de qualification responsive ajoutés (statique et navigateur optionnel).
- Tests Node et statiques avant/après réussis ; moteurs, ressources, PDF et URL conservés. Chromium cible absent avant/après : aucune capture ou validation graphique. V13 livrée avec qualification partielle ; V14–V16 non réalisées.

## V13.1 — Développement coordonné avec des agents IA
- Ajout d'une étude éditoriale bilingue `src/html/orchestration-ia.html` et `en/src/html/orchestration-ia.html`, accessible depuis l'accueil et le parcours.
- Présentation du cadrage, de la coordination d'agents, de la validation humaine, des tests, de la sécurité et de la maintenabilité. Le portfolio illustre la démarche ; aucun gain de productivité quantifié ni nouvelle responsabilité professionnelle ne sont revendiqués.
- Conservation de tous les styles, scripts d'exécution, moteurs, CV et anciennes ressources. 18 paires principales.
- Tests Node et statiques réussis ; Chromium toujours bloqué. V14 reste le prochain incrément.

## V14 — Accessibilité (qualification partielle)
- 18 paires FR/EN : destinations d'évitement focusables, focus bicolore, navigation mobile et état des onglets améliorés ; aucun changement de composition éditoriale.
- Laboratoire : contrastes et états, journal MCPS incrémental, annonces de résultats et de recherche, Tetris clavier limité au plateau et pause initiale reduced-motion, sonde Neural X/Y, formes et tirets indépendants de la couleur.
- Six vidéos muettes : description reliée au texte existant, commandes natives ; cinq PDF conservés, non balisés.
- Nouveau contrôle statique tests/check-accessibility.py, tests DOM/WASM enrichis ; rapport docs/ACCESSIBILITE.md. Chromium reste inexécutable : responsive réel, clavier réel, lecteur d'écran et conformité complète non validés.

## V15 — Performance, SEO et sécurité (30 décembre 2026)
- Six posters WebP sans perte (originaux conservés), images dimensionnées et vidéos en preload none ; optimisation du chargement des ateliers et des boucles Tetris/Neural sans changement des moteurs.
- SEO des 18 paires : métadonnées harmonisées, visuels de partage existants, ProfilePage/Person, sitemap bilingue, robots, 404, .nojekyll ; pages historiques conservées avec noindex.
- Encodage des contenus de cartes historiques, recherche littérale, liens externes isolés, intégrité Leaflet, version Plotly figée ; risque connu Plotly non résolu, CSP seulement proposée.
- Six suites existantes et deux nouveaux contrôles réussis ; HTTP local, MIME WASM/PDF et conservation des ressources vérifiés. Rapports PERFORMANCE, SEO, SECURITE. Chromium encore bloqué, aucune mesure de temps de rendu ni conformité complète revendiquée. V16 reste à réaliser.

## V16 — qualification finale (30 décembre 2026)
- Qualification locale des 18 paires, 8 ateliers FR/EN, quatre CV principaux et ancien PDF ; matrice de 342 critères à cocher et 8 obligations transversales, notation indicative 71/100, simulations expertes.
- Budget historique : migration CDN Plotly 1.58.5 vers 2.35.3 pour sortir de la plage CVE-2023-46308 ; erreurs de tracé asynchrones et absence CDN gérées, encodage de population. Contrats testés avec stub, pas de qualification CDN/rendu.
- Runner E2E ScanGUI ajusté au chargement différé et option CSP de recette locale, non activée publiquement. Trois tentatives navigateur bloquées.
- Huit suites V15 réussies, deux nouvelles (budget et conservation/PDF). Aucun moteur, CV, média ni CSS modifié ; aucune publication. Avis NON QUALIFIÉ pour mise en production sans levée des portes de docs/PUBLICATION.md.

## V16.1 — 2026-12-30
- Qualification réelle limitée à Qt WebEngine/Chromium 83 : 36 pages × 8 tailles avant/après, captures et 16 scénarios FR/EN.
- Corrige le centrage .shell sur navigateur ne supportant pas margin-inline et les appels DOM replaceChildren / Object.hasOwn des ateliers, sans modifier les moteurs ni CV.
- Ajoute preuves privées et contrôle de destinations PDF ; dix suites réexécutées.
- Note 77/100, non qualifié ; CSP testée en échec et non activée, réserves modernes, CDN, performance, accessibilité et confidentialité maintenues. Aucun déploiement.


## V16.2 — qualification ciblée (30 décembre 2026)
- Firefox 153 opérationnel : scénarios FR/EN, tactile émulé, CSP locale ; clavier natif Qt et Firefox ; axe-core avant/après.
- Contrastes corrigés sur trois feuilles CSS ; libellés tronqués du graphique historique corrigés, valeur et légende conservées. Plotly réel version 2.35.3 via distribution alternative, CDN production non qualifié.
- Audit structure PDF, contrôles externes et SRI Leaflet, manifest de publication candidat ; aucune modification des CV ou moteurs ni déploiement.
- Preuves, rapports et matrice actualisés ; note 80/100, NON QUALIFIÉ, réserves P0/P1 ouvertes.

## V16.3 — Correctif du monogramme
- Empêche la coupure de GL. dans le logo partagé : largeur minimale intrinsèque, retour à la ligne désactivé localement. Test Chromium 144 sur fragment HTML/CSS aux huit largeurs ; recette complète non rejouée.
