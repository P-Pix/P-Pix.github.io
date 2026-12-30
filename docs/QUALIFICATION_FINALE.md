# Qualification finale V16 — 30 décembre 2026

**Avis : NON QUALIFIÉ pour une publication sans réserves.** Livraison technique effective, recette locale réussie, mais publication non recommandée tant que les portes P0/P1 de PUBLICATION.md ne sont pas levées. Aucun déploiement.

## Référence et méthode

Archive V15, 159 fichiers, CRC valide ; SHA-256 fb9e75500da4be18714e40ac60250c0b4b4ed10991c5ceb2706bb2bf928a552c. Extraction séparée. Qualification de niveau 5 Development Orchestrator et Qualifier Logiciel Métier ; revue du cahier des charges, rapports V5–V15 et CHANGELOG, spécialités UI, code, documentation, responsive, RGAA, performance, sécurité, dépendances, architecture, non-régression. Matrice individualisée : MATRICE_CONFORMITE.md. Notes et parcours : EVALUATION_FINALE.md.

Architecture constatée : HTML statiques FR et EN, CSS/JS partagés, trois WASM locaux, 7 expériences C++ et 1 maquette HTML ; 18 pages historiques FR et 404. Pas de backend, framework, collecte ajoutée ni modification des moteurs. Les 36 pages principales ne chargent pas de CDN ; les cartes historiques utilisent Leaflet et tuiles tierces, le budget utilise Plotly. Les deux applications métier sont décrites, non livrées.

## Anomalies et corrections V16

| ID | Priorité | Anomalie | Correction / preuve | Limite |
|---|---|---|---|---|
| V16-01 | P1 | Plotly 1.58.5 inclus dans la plage CVE-2023-46308 | URL CDN 2.35.3 (au-delà de 2.25.2 correctif), conserver newPlot bar/pie/sunburst/annotations ; test des quatre contrats de tracé et tous filtres en Node avec stub | CDN non téléchargé, exécution et rendu réels non qualifiés ; aucune garantie de sécurité globale |
| V16-02 | P2 | Rejet asynchrone de newPlot non capturé par try/catch de initCharts ; absence CDN | plotChart async capture erreur synchrones/asynchrones, message local et carte/synthèse préservées ; tests de rejet et absence | Vérifier comportement visuel, changements rapides de filtre |
| V16-03 | P2 | Population JSON interpolée en HTML sans encodage | escapeHtml sur les deux sorties ; contrôle syntaxique et test helper | Revue des autres données historiques et tests navigateur |
| V16-04 | P1 | Test E2E ScanGUI attend un moteur qui n'est plus requis en V15 | attend le panneau et compteur non nul au lieu de is-ready uniquement pour ScanGUI ; syntaxe vérifiée | E2E pas exécuté (binaire absent) |
| V16-05 | P1 | CSP proposée non testable facilement | Option --csp du test Playwright, en-tête local limité aux 36 pages ; collecte des erreurs console CSP | Exécution navigateur bloquée, **aucune CSP activée dans le site** |

Références : https://github.com/advisories/GHSA-wjc4-73q6-gv3m ; https://github.com/plotly/plotly.js/issues/7315 (version 2.35.3, explicitement figée), https://plotly.com/javascript/plotlyjs-function-reference/ ; https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/ (RGAA 4.1.2) et https://www.w3.org/TR/WCAG22/. Le RGAA 4.1.2 s'appuie sur WCAG 2.1 ; WCAG 2.2 contrôlé en complément, aucun taux de conformité. Pas d'audit réglementaire ni de test offensif.

## Preuves

Les huit suites passent avant/après ; verify-budget.mjs et check-final.py ajoutés. Voir docs/preuves-v16/*.log et TESTS.md. 55 HTML, 18 paires, 1225 références, 242 fragments, 0 défaut détecté ; 107 fichiers servis via HTTP local, exactitude octet et types PDF/WASM ; syntaxe JS sur tous scripts. check-final confirme 159 anciens fichiers présents, 63 protégés dont les assets, moteurs, EN et CSS identiques. Quatre PDF principaux rendus via PyMuPDF et inspectés, tous textes extractibles et 23 annotations de liens au total ; ancien PDF également extractible. Aucun des cinq n'est balisé. Les destinations externes et sélection manuelle non testées. Aucune compilation des moteurs en V16 : environnement clang++ indisponible, binaires d'origine exécutés.

## Contrôles bloqués et réserves conservées

Chromium système : trois tentatives avant/après et CSP, sortie 2 (binaire cible absent, 127). Pas de Firefox/Lighthouse disponibles. Aucun screenshot du site, ni viewport réel, navigation clavier, tactile ou zoom 125/150/200/400 %, performance navigateur, audit axe/Pa11y, lecteur d'écran. Contrats statiques de 36 pages, 24 blocs focusables uniquement. Matrice des huit largeurs : chacune BLOQUÉ ; 320, 375, 390, 768, 1024, 1280, 1440, 1920. Portrait/paysage BLOQUÉ ; zoom réel BLOQUÉ. Les six MP4 d'origine muets et les schémas sont conservés ; alternatives complètes et compatibilité graphique non validées. Les 18 historiques FR restent hors traduction principale et non indexées ; pas d'attestation de leurs licences, de l'exactitude des données ni des anciens liens. Les CV et les études professionnelles doivent être autorisés par le propriétaire ; recherche de quatre signatures de secrets sur 79 fichiers sources sans correspondance ne garantit pas la confidentialité. GitHub/LinkedIn/contact : structure des liens cohérente, accès distant et transmission réelle non testés. Aucun test de disponibilité des dépôts natifs ou benchmark graphique de sites externes refait. Benchmark V5 : 10 références textuelles, dont un CV et une étudiante ; ne satisfait pas intégralement le critère 10 portfolios professionnels et studios. À compléter.

## Revue des 18 paires

| Page (même chemin EN) | Observation de structure/contenu | Reste |
|---|---|---|
| index.html | Nom, cible, 4 réalisations, CV directs, portrait | Premier écran réel |
| src/html/cv.html | Chronologie, domaines de compétences, 2 CV | Vérifier faits/dates avec auteur |
| src/html/contact.html | Mail, GitHub, LinkedIn, CV | Validité externe |
| src/html/recherche-emploi.html | Cibles et projets de preuve | Validité des offres, aucun ciblage inventé |
| src/html/orchestration-ia.html | Cadrage, contrôle humain, tests, exemple portfolio | Rendu, relecture auteur |
| src/html/projets-professionnels.html | 2 études anonymisées, schémas et responsabilités | Autorisation |
| src/html/projets.html | Catalogue éditorial, 8 projets, anciens liens | Filtres et affichage réel |
| src/html/projet-telemetrie.html | Flux, CRC, relecture | Dépôt et test natif |
| src/html/projet-mission-control.html | Sessions, commandes et supervision | Idem |
| src/html/projet-binary-log.html | File, pipeline, I/O | Idem |
| src/html/projet-driver-bus.html | Transport substituable, erreurs | Idem |
| src/html/projet-embedded-driver.html | API typée, capteurs simulés | Idem |
| src/html/projet-scangui.html | Sources de données, maquette annoncée | Capture GTK et natif |
| src/html/projet-tetris.html | Règles, IA, LAN distingué du web | Natif, rendu |
| src/html/projet-neural.html | Apprentissage, limites du portage | Natif, rendu |
| demos/index.html | 6 panneaux, erreur CRC, maquette, repli | DOM réel |
| demos/tetris/index.html | Plateau, raccourcis locaux, pause | Jeu au clavier/tactile réel |
| demos/neural/index.html | Sonde, entraînement, textes alternatifs | Canvas réel et accès assisté |

Tous les fichiers de paire sont structurellement contrôlés et leurs titres/sections/extraits textuels relus ; aucun audit linguistique exhaustif indépendant ni rendu navigateur revendiqué. La répétition du catalogue et des fiches ainsi que les interfaces historiques contrastent encore avec l'ambition éditoriale, sans justification de nouvelle refonte dans cet incrément.

# V16.1 — reprise corrective, 30 décembre 2026

**Avis actualisé : NON QUALIFIÉ pour publication au sens strict du cahier.** Les contrôles auparavant bloqués progressent substantiellement, mais plusieurs portes P0 et P1 de PUBLICATION.md restent ouvertes. Aucun déploiement.

Source : ZIP V16, 171 fichiers, SHA-256 99a3810bee30da45fba8aa6646bedc679960a12a925644d3a8f0683517f206da, extraction séparée. Exécution de Development Orchestrator et Qualifier Logiciel Métier ; revue des dossiers, qualifications et réserves précédentes, sans nouveau périmètre.

## Résultats nouveaux et corrections

| Contrôle | Observé | Statut |
|---|---|---|
| Navigateur système récent | chromium : binaire absent ; Firefox et Lighthouse indisponibles ; navigateur distant ne peut atteindre localhost | Bloqué pour navigateurs cibles récents |
| Solution locale réelle | Qt WebEngine 5.15.2, UA Chrome 83.0.4103.122, HTTP local, aucune page simulée | Exécuté, limité à ce moteur ancien |
| 36 pages × 8 largeurs avant/après | 288 mesures exactes avant ; 286 exactes après + 2 reprises exactes (taille mal synchronisée par l'outil) ; aucun débordement horizontal global >1 px | Validé sur moteur de secours, pas conformité responsive complète |
| 390/1440 | 72 captures de viewport avant et 72 après, examinées en planches ; deux reprises correctes. Asymétrie desktop, ordre éditorial mobile, portrait, titres et CV visibles. Espacements flex et fils d'Ariane parfois serrés (ancien moteur) | Partiel |
| Orientation/zoom | 8 fenêtres 844×390 paysage ; 8 pages × zoom réel Qt 125/150/200 % avant correction, sans débordement global. 1280 à 125 % donne innerWidth 1024, 150 % 853, 200 % 640 | Partiel ; pas de reprise complète après, pas tactile ni appareil réel |
| Démonstrations | Avant : replaceChildren indisponible sur 5 appels, Tetris affiche repli. Après : 16/16 scénarios DOM FR/EN (clics et événements clavier programmatiques, pas de gestes réels) | Partiel ; scénarios sur moteur réel, tests E2E modernes à compléter |
| Navigation | Menu ouvert, Échap referme et restitue focus, query/fragment sélecteur conservés sur FR/EN | Partiel ; tabulation native, changement de page, lecteur d'écran, JS désactivé à reprendre |
| Contrastes | Couleurs calculées de cinq couples FR/EN, rapports 14,19 ; 9,47 ; 9,47 ; 6,80 ; 10,25 | Pass sur ces couples, pas RGAA exhaustif |
| PDF | 5 extractibles, 4 principaux inchangés ; 10 destinations internes des annotations résolues, 8 externes HTTPS et 5 URIs contact syntaxiquement vérifiés. PDF non balisés | Partiel |
| CSP | 6 tests réels (3 moteurs × 2 langues) échouent : 'wasm-unsafe-eval' non reconnu par Chrome 83, compilation WASM refusée. Politique non activée, aucun contournement unsafe-eval | Échec sur moteur de secours ; reprendre sur navigateur récent |
| Plotly/Leaflet | CDN Plotly non obtenu (timeout) ; 4 contrats Node et repli passent ; advisory Plotly confirme correctif 2.25.2. Leaflet advisory non revu, version corrigée non indiquée | Partiel, graphiques et CDN réels non qualifiés |
| Performance/SEO | Dix suites réexécutées, HTTP et métadonnées OK ; pas de Lighthouse, LCP/CLS/INP, indexation ou partage mesurés | Partiel |
| Confidentialité/licences | Deux fichiers licence présents (site et neural), 4 signatures de secrets sur 79 fichiers sans match, pas de nouvelle donnée. Autorisation auteur et droits médias historiques non établis | Partiel, P0 ouvert |
| Liens externes | Tentatives web des destinations publiques/HTTP sans preuve de contenu distant, proxy/timeout ; aucune destination déclarée rompue | Bloqué |

Corrections de production ciblées : demos/assets/labs.js (4 appels de vidage DOM), demos/tetris/tetris.js (vidage et appel Object.hasOwn non disponible sur Chromium 83, vérifié par événement clavier après remplacement compatible), src/css/style.css (marges physiques de secours pour .shell avant margin-inline, car l'ancien navigateur rapporte CSS.supports false). Avant, le contenu touchait le bord ; après, l'accueil EN à 390 a une marge mesurée de 17,55 px. Pas de modification des contenus professionnels, URL, CV, C++, WASM ni identité graphique. Test de conservation autorise exclusivement cette substitution CSS précise. Le reste des écarts de flex-gap propres à Chrome 83 n'entraîne pas d'évolution globale du design.

Preuves : docs/preuves-v16_1/ ; 10 suites à code 0, test supplémentaire PDF, 171 fichiers d'origine présents, 62/63 fichiers protégés strictement identiques et 1 modification CSS explicitement vérifiée. Aucune affirmation de compatibilité moderne à partir de Chrome 83. Aucun score de performance inventé. Note actualisée : 77/100 (EVALUATION_FINALE.md).


## V16.2 — campagne réserves (30 décembre 2026)

**NON QUALIFIÉ au sens strict du cahier.** Les 20 captures représentatives (premiers écrans FR/EN) et deux captures Plotly avant/après ont été effectivement examinées ; pas toutes les captures en profondeur. Les preuves suivantes améliorent la recette ; elles ne certifient pas une conformité exhaustive ni n'autorisent de déploiement.

- Firefox 153.0, matrice des pages sur V16.1 : 288/288 contrôles de largeur réussis (sur 288 prévus), 36 URL distinctes, 8 largeurs abordées. Pas une mesure du zoom navigateur ni un appareil physique.
- Firefox, candidat CSP via en-tête HTTP local : 40/40 contrôles réussis, dont 16 scénarios nominaux de démonstration FR/EN et six scénarios de toucher émulé. Sans CSP : 40/40 contrôles réussis, mêmes scénarios. Le statut des autres interactions est dans les journaux.
- Firefox sur V16.2 après corrections : 46/46 contrôles complémentaires réussis, notamment clavier, retour de copie, PDF HTTP et disposition sur échantillon, selon firefox-extra.jsonl.
- axe-core 4.10.3, règles étiquetées WCAG 2 A/AA, 2.1 A/AA et 2.2 AA, Firefox 1440 px : avant 46 états, 42 avec violation, 120 occurrences de nœuds en contraste insuffisant ; après première correction 8 occurrences restantes ; après retest ciblé ScanGUI, cumul de 46 états, 0 avec violation, 0 occurrences, 42 états demandant vérification manuelle (incomplete), 0 erreurs d'exécution. Un état correspond à une page ou à un panneau visible du laboratoire, et les occurrences ne sont pas des défauts uniques.
- Qt Chrome 83 : 8 scénarios clavier natifs réussis (Tab, Entrée, Échap, flèches, Espace), événements isTrusted ; 2 arbres d'accessibilité d'accueil. Ce n'est pas Chromium récent ni un lecteur d'écran.
- Plotly 2.35.3 réel : quatre graphiques SVG, filtres, reset, dix marqueurs Leaflet, absence de Plotly simulée et quatre messages de repli, réussis avant/après sur Firefox. Distribution alternative vérifiée, CDN de production non obtenu. Tuiles externes bloquées intentionnellement en recette.
- 5 PDF, textes et liens conservés, titres présents, aucun balisage structurel ni MarkInfo ; 2 langues EN déclarées, 3 FR non déclarées ; sans dépassement de boîte géométrique de texte. Pas de certification PDF/UA.
- Liens externes : 8/12 réponses HEAD HTTP 200, 4 temporisations ; JS/CSS Leaflet téléchargés et SRI contrôlée. Pas de visite de service interne. Manifest de publication : 123 fichiers candidats, 55 HTML, 1225 références locales, 0 non résolue (manifest à reproduire).

Corrections fondées sur preuves :
- `src/css/style.css` : fil d'Ariane de #66778e (3,93:1) vers le jeton --muted ; bouton Contact actif illisible (texte et fond identiques sur capture), texte et indicateur blancs, contrôlés à 390/1440 FR/EN.
- `demos/assets/labs.css` : #687991 (3,82:1) et #66778b (3,95:1) vers #526176 ; icônes texte ScanGUI de #4479a9 (4,0:1) à #315d86.
- `demos/assets/playground.css` : texte introductif #5b718b (4,32:1) vers #526176.
- `src/js/budget-cuclm-updated.js` : libellés de secteur hors cadre sur capture ; pourcentage dans le secteur, noms conservés dans la légende et au survol. Aucun changement de valeurs ni des filtres.
- `tests/check-final.py` : autorisations strictement ciblées des remplacements CSS ci-dessus, afin de garder la comparaison des octets. `tests/check-publication.py` : manifest et vérification des références de la copie publique candidate.
Aucun autre fichier de production changé ; moteurs, CV, HTML, ressources, URL, contenus professionnels et direction générale conservés.

Restent : Chromium récent (installation non aboutie), Lighthouse mobile/desktop et données terrain, lecteur d'écran, contrastes/zoom et reflow réels exhaustifs, appareils physiques, CDN Plotly effectif et tuiles, arbitrage du risque Leaflet, CSP multi-navigateurs (inactive), droits sur médias/données et autorisation propriétaire, vérification des liens externes en échec et des pages historiques restantes. L'ensemble des anciennes réserves non couvertes demeure. Preuves privées : docs/preuves-v16_2. La publication n'a pas été effectuée.
