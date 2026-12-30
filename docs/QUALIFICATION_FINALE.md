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
