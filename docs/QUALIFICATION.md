# Qualification V5
| ID | Critère | Priorité | Méthode / attendu | Observé | Statut | Suite |
|---|---|---|---|---|---|---|
| Q01 | Archive et ressources | P0 | Extraction et liens locaux existants | 35 HTML, aucune cible locale manquante détectée | VALIDÉ | Retester après changements |
| Q02 | Moteurs de démonstration | P0 | Tests Node existants | 10 tests et 2 moteurs réussis | VALIDÉ | Tester les interfaces navigateur |
| Q03 | Benchmark | P1 | 10 références et rendu | 10 contenus indexés, pas de rendu | PARTIELLEMENT VALIDÉ | V6 |
| Q04 | CV | P0 | CV adaptés aux cibles | CV C++ présent, autre PDF orienté doctorat | PARTIELLEMENT VALIDÉ | V11 |
| Q05 | Identité visuelle | P0 | Rendu sans tableau de bord | Non examiné dans navigateur | À VÉRIFIER | V6 |
| Q06 | Accessibilité, responsive, SEO, sécurité | P1 | Contrôles dédiés | Non qualifiés | À VÉRIFIER | V13–V15 |

Les autres exigences du cahier des charges restent à vérifier. Pas de validation globale.

## V6
| ID | Critère | Statut | Preuve / limite |
|---|---|---|---|
| Q05 | Direction artistique | ANALYSÉ STATIQUEMENT | CSS partagé : titres, palette, composition, suppression des cadres décoratifs ; rendu non observé |
| Q02 | Moteurs | VALIDÉ | 10 tests et 2 moteurs Node |
| Q06 | Responsive | ANALYSÉ STATIQUEMENT | Seuils 900 et 600 px ; pas de test visuel |
| Q03 | Benchmark visuel | À VÉRIFIER | Aucun nouveau site externe examiné |

## V7
| ID | Critère | Statut | Preuve / limite |
|---|---|---|---|
| Q07 | Accueil concis | VALIDÉ | 1015 à 263 mots ; quatre réalisations |
| Q08 | Accès locaux accueil | VALIDÉ | Cibles et fragments vérifiés par script |
| Q09 | Conservation des ressources | VALIDÉ | Comparaison binaire avec V6 hors accueil, CSS et documentation |
| Q10 | Première impression et rendu | À VÉRIFIER | Chromium sans capture ; pas de test recruteur |
| Q02 | Moteurs | VALIDÉ | 10 tests et 2 moteurs réussis |

## V8
| ID | Critère | Statut | Preuve / limite |
|---|---|---|---|
| Q11 | Deux études de cas | VALIDÉ | HTML, ancres conservées, architecture et parcours génériques |
| Q12 | Confidentialité | ANALYSÉ STATIQUEMENT | Aucun code, capture ou donnée interne ajouté ; autorisation de publication à confirmer par le propriétaire |
| Q13 | Tests et déploiement professionnels | PARTIELLEMENT VALIDÉ | Description générale ; preuves internes non publiées |
| Q14 | Rendu des études de cas | À VÉRIFIER | Chromium sans capture |
| Q09 | Conservation | VALIDÉ | Comparaison binaire avec V7 hors page professionnelle, CSS et suivi |

## V9
| Critère | Statut | Preuve / limite |
|---|---|---|
| Catalogue et huit études | ANALYSÉ STATIQUEMENT | Neuf HTML modifiés, compositions et diagrammes adaptés |
| Sources natives | PARTIELLEMENT VALIDÉ | Documentation héritée ; tentative GitHub échouée (DNS), pas de nouvelle compilation native |
| ScanGUI | PARTIELLEMENT VALIDÉ | Vidéo de tests et maquette existantes ; aucune capture GTK disponible |
| Liens et ancres | VALIDÉ | Contrôle des neuf pages, aucun défaut local |
| Moteurs | VALIDÉ | 10 tests et 2 moteurs WASM |
| Rendu | À VÉRIFIER | Chromium sans capture |
| Conservation | VALIDÉ | Comparaison binaire avec V8 hors neuf HTML, CSS et suivi |


## V10
V10 : VALIDÉ : compilation des trois WASM (identiques à V9), suites Node 10/10 et 2 moteurs, syntaxe JS, liens locaux et IDs des trois pages. ANALYSÉ STATIQUEMENT : guides, repli, clavier, pause. BLOQUÉ : Chromium timeout 7 s, aucun rendu. Mobile, lecteur écran, erreurs réseau et performance navigateur à vérifier. Pas de conformité RGAA revendiquée.

## V11
CV : VALIDÉ pour présence, PDF une page et liens locaux ; CV Full Stack rédigé à partir des CV existants et des études V8. CV C++ conservé ; CV doctoral conservé mais non recommandé. Rédaction : PARTIELLEMENT VALIDÉ, inventaire des 35 HTML et corrections ciblées, pas de relecture exhaustive des pages historiques. Parcours : simulation experte, pas de test utilisateur. Liens externes et rendu navigateur : À VÉRIFIER. Autorisation de publication professionnelle à confirmer.

## V12
PARTIELLEMENT VALIDÉ : 14 synthèses anglaises, navigation statique, métadonnées et liens alternatifs. Traduction intégrale, CV anglais, messages dynamiques et validation navigateur restent ouverts. Les liens vers les contenus français sont explicitement signalés. Aucun changement de moteur.

## V12 FINAL — qualification ciblée (29/12/2026)

| ID | Exigence / priorité | Méthode et attendu | Observé / preuve | Statut | Suite |
|---|---|---|---|---|---|
| I18N-01 | P0 source et conservation | ZIP CRC + comparaison binaire | Deux copies V12 identiques ; sources CPP, WASM, trois PDF FR et médias inchangés | VALIDÉ | Retester V13 |
| I18N-02 | P0 équivalents détaillés | Relecture des textes et parité des structures | 17 paires, 8 fiches personnelles ; les 14 synthèses remplacées, 3 EN ajoutées | ANALYSÉ STATIQUEMENT | Relecture externe et rendu |
| I18N-03 | P0 URL, ancres, ressources | tests/check-i18n.py, 52 HTML | 1180 liens locaux, 235 fragments ; zéro défaut détecté, parité anchors/structures d'intérêt | VALIDÉ | Contrôle HTTP réel |
| I18N-04 | P0 sélecteur | Links natifs, requête et fragment | 34 pages, sélecteur réciproque ; harnais Node valide query/hash dans FR/EN | PARTIELLEMENT VALIDÉ | Clavier et sans JS réels ; query/hash sans JS non transportés |
| I18N-05 | P0 huit démos FR/EN | verify-i18n.mjs + moteur réel dans Node | Scénarios STGS, MCPS, queue, LHBD, EDDS, ScanGUI, Tetris, Neural réussis dans deux langues ; 3 erreurs de chargement simulées par langue | PARTIELLEMENT VALIDÉ | Navigateur, Canvas réel, tactile, clavier |
| I18N-06 | P0 CV | PDFs A4, texte, liens et rendu | 2 nouveaux PDF EN une page chacun, 2698 et 1826 caractères extraits ; 8 et 5 liens inspectés ; PDF FR inchangés | VALIDÉ pour fichier, rendu PDF et liens présents | Tester URL production après déploiement ; PDF/UA V14 |
| I18N-07 | P1 lang et métadonnées | Contrôles lang et canonical/hreflang | 17 paires en/fr, titres/descriptions distincts, OG renseigné | VALIDÉ structurellement | Indexation/partage et SEO V15 |
| I18N-08 | P1 parité visuelle | Rendu Chromium attendu | L'exécutable Chromium cible est absent ; aucune capture web | BLOQUÉ | V13 et contrôle visuel toutes pages principales |
| I18N-09 | P1 contenu historique et médias | Préserver sans mélange non signalé | 18 HTML historiques FR ; liens FR indiqués ; vidéos originales signalées dans EN | PARTIELLEMENT VALIDÉ | Localisation éventuelle des archives et médias, non requise pour le périmètre principal |
| I18N-10 | P0 non-régression moteurs | Node verify.mjs, verify-games.mjs avant/après | 10/10 et 2 moteurs, identité binaire | VALIDÉ | V13 |
| I18N-11 | P1 confidentialité | Revue des traductions de cas professionnels | Aucune nouvelle donnée interne ou responsabilité ajoutée ; autorisation de publication inchangée à confirmer | ANALYSÉ STATIQUEMENT | V15 et validation propriétaire |

La réalisation principale V12 est livrée ; la qualification navigateur et visuelle demeure **partielle**. Les CV anglais et textes principaux antérieurement manquants existent désormais. Aucun résultat de V13, V14, V15 ni de qualification finale V16 n'est acquis. Les réserves historiques (benchmark visuel, sources natives, confidentialité, tests navigateur, vérification liens externes) demeurent. Pas de note globale recalculée sans qualification complète.

## V13 — responsive design (29/12/2026)

| ID | Exigence / priorité | Méthode et attendu | Observé / preuve | Statut | Correction / suite |
|---|---|---|---|---|---|
| R13-01 | P0 source et intégrité | CRC, extraction, comparaison SHA-256 | 135 fichiers d'origine présents ; 35 protégés identiques | VALIDÉ | Aucun moteur, média ou PDF modifié |
| R13-02 | P0 17 paires FR/EN, CV, liens | check-i18n.py et check-responsive.py | 52 HTML, 17 paires, 1180 références, 235 fragments, zéro défaut détecté ; cinq PDF identiques | VALIDÉ (statique) | Contrôle HTTP réel ouvert |
| R13-03 | P0 navigation et sélecteur | Contrat CSS/JS, liens natifs, harnais query/hash | 34 pages avec viewport/menu/liens ; Node FR/EN PASS | PARTIELLEMENT VALIDÉ | Seuil 1100/1101 px ; clavier, sans JS réel, menu ouvert et focus à vérifier |
| R13-04 | P0 compositions 320–1920 px | Revue CSS puis rendu aux huit largeurs | Grilles, titres, espaces, mots longs, figure et portrait adaptés dans le code ; aucun rendu | ANALYSÉ STATIQUEMENT | Captures et détection de débordements à exécuter |
| R13-05 | P0 huit ateliers par langue | Tests WASM, DOM simulé, navigateur tactile | 10 scénarios, 2 moteurs, huit ateliers FR et EN réussis ; contrôles de lab adaptatifs | PARTIELLEMENT VALIDÉ | E2E et tactile physique restent à vérifier |
| R13-06 | P1 trames, commandes, images | Revue CSS et structure DOM | 24 zones de code focusables ; monospace et scroll local | ANALYSÉ STATIQUEMENT | Clavier et lisibilité réelle non testés |
| R13-07 | P0 Tetris / Neural orientations | DOM et moteurs, puis tests portrait/paysage | Tetris six actions rapprochées du plateau, Neural dimensions natives préservées, WASM identiques | PARTIELLEMENT VALIDÉ | Contrôles de rendu et interactions tactiles bloqués |
| R13-08 | P1 zoom 125/150/200 % | Zoom réel et reflow | Aucune session Chromium ; test proxy préparé | BLOQUÉ | Exécuter le zoom réel sur un navigateur |
| R13-09 | P0 qualification visuelle | Test Playwright avant/après, captures | Les deux tentatives échouent au lancement, binaire cible absent | BLOQUÉ | Exécuter tests/verify-responsive.py puis examiner les captures |

Aucun score responsive ni note globale n'est recalculé. V13 **livrée, qualification partielle**. Les réserves V12 FINAL (médias originaux, historiques FR, liens externes, autorisation professionnelle, navigateur) sont conservées. V14, V15 et V16 restent à réaliser et qualifier.

## V13.1 — complément éditorial demandé

| Critère | Statut | Preuve / limite |
|---|---|---|
| Deux pages d'orchestration FR/EN, accessibles depuis accueil et parcours | VALIDÉ (structure statique) | `check-i18n.py` : 54 HTML, 18 paires, 1218 références, 241 fragments, zéro défaut détecté |
| Réutilisation des styles et contraintes V13 | ANALYSÉ STATIQUEMENT | `check-responsive.py` : 36 pages, 24 blocs focusables ; aucun CSS ou JS de production modifié |
| Fonctionnalités et moteurs existants | VALIDÉ | Tests Node 10 scénarios, 2 moteurs, 8 ateliers FR et EN ; identité binaire des fichiers moteurs |
| Rendu de la nouvelle page, focus, zoom, tactile | BLOQUÉ | Chromium non exécutable ; aucune capture ni mesure de reflow |
| Exactitude des affirmations | ANALYSÉ STATIQUEMENT | Méthode déclarée par l'auteur, exemple vérifiable du portfolio ; aucun benchmark ou gain chiffré inventé |

Les réserves V12 FINAL et V13 restent ouvertes. V14, V15 et V16 non réalisées.

## V14 — accessibilité ciblée (29/12/2026)

| ID | Critère | Résultat et statut |
|---|---|---|
| A14-01 | Sémantique FR/EN et évitement | VALIDÉ statiquement : 36 pages, langue, H1, main focusable, ancres, ID et références ARIA vérifiés |
| A14-02 | Clavier, navigation, focus | PARTIEL : CSS/JS corrigés, raccourcis Tetris et contrôles Node vérifiés ; navigateur et lecteur d'écran bloqués |
| A14-03 | Contrastes et couleur | ANALYSÉ STATIQUEMENT : exemples corrigés et rapports calculés dans ACCESSIBILITE.md ; aucun audit pixel/complet |
| A14-04 | Images, vidéos, canvas | PARTIEL : 32 images avec alt, 12 vidéos avec contrôle/description, 8 canvas nommés ; alternative visuelle exhaustive non validée |
| A14-05 | Laboratoire | PARTIEL : 8 ateliers FR/EN, tests C++ WASM et DOM simulé, états/clavier/sonde ; test réel bloqué |
| A14-06 | PDF | PARTIEL : 5 PDF intacts, texte extrait, aucun balisage ; ordre de lecture/PDF-UA non validés |
| A14-07 | Responsive et zoom hérités | BLOQUÉ : échec réel au lancement Chromium, aucun viewport exécuté |
| A14-08 | Conservation | VALIDÉ fichier : tous fichiers d'origine présents, ressources assets et demos/engine bit à bit identiques, tests existants réussis |

V14 livrée, qualification partielle. Aucun taux de conformité. Les limites de V12 FINAL, V13 et V13.1 demeurent lorsque non levées. V15 puis V16 ; requalification navigateur et accessibilité assistée nécessaire avant verdict final.

## V15 — qualification partielle
| Critère | Statut | Preuve / réserve |
|---|---|---|
| Référence et poids des ressources | VALIDÉ (fichiers locaux) | PERFORMANCE.md, measure-resources.py : accueil FR −28 %, catalogue FR −49,7 %, six posters sans perte |
| Chargements des démos et boucles | PARTIELLEMENT VALIDÉ | Node DOM simulé et WASM réel : chargement ScanGUI différé, pause/visibilité ; CPU, FPS et interactions réelles non mesurés |
| SEO des 18 paires | VALIDÉ (structure statique) | check-v15.py : 36 entrées sitemap, alternates, métadonnées, images, JSON-LD, 404 ; indexation et partage réels non vérifiés |
| Sécurité défensive | PARTIELLEMENT VALIDÉ | SECURITE.md : encodage, tests isolés, SRI Leaflet, recherche de secrets ; Plotly CVE-2023-46308 non corrigée, CSP non activée |
| GitHub Pages | PARTIELLEMENT VALIDÉ | 107 ressources servies et comparées via HTTP local, MIME WASM/PDF ; configuration et déploiement réels non vérifiés |
| Non-régression | VALIDÉ (suites locales) | Six suites existantes, deux nouvelles, intégrité des fichiers protégés |
| Performance navigateur et réserves V13/V14 | BLOQUÉ | Chromium cible absente avant et après ; Lighthouse, Firefox et qualification réelle indisponibles |

Les réserves antérieures demeurent, notamment données/médias historiques, liens externes, autorisation professionnelle, responsive et accessibilité navigateur, PDF non balisés et alternatives graphiques partielles. Aucun score Lighthouse, taux RGAA/WCAG ou score global recalculé. V15 livrée avec qualification partielle ; V16 doit reprendre les critères P0/P1 et toutes les réserves, et traiter la vulnérabilité historique avant recommandation de publication.

## V16 — bilan final de la campagne
Voir QUALIFICATION_FINALE.md, MATRICE_CONFORMITE.md, EVALUATION_FINALE.md et PUBLICATION.md. Tests de référence et après corrections réussis. Note indicative 71/100, non comparable directement au 37/57 initial ; 46/57 sur même sous-ensemble. Les 18 paires, 8 ateliers FR/EN (moteurs réels et DOM simulé), 4 CV et ressources sont préservés. Version Plotly corrigée pour la plage de l'avis ciblé, CDN/rendu non vérifiés ; CSP testable localement mais non activée. Les critères visuels, navigateur, accessibilité complète, sécurité/confidentialité et licence non démontrés restent ouverts. Avis NON QUALIFIÉ, V16.1 obligatoire avant recommandation de publication.

## V16.1 — statut courant
77/100 contre 71/100 ; NON QUALIFIÉ pour publication au sens du cahier. Voir QUALIFICATION_FINALE.md, EVALUATION_FINALE.md et PUBLICATION.md. Tests statiques/Node réussis ; réelle qualification partielle sur Qt/Chrome 83, 36 × 8, 16 scénarios. Les réserves de navigateur moderne, tactile, RGAA/WCAG intégral, performance, CSP et confidentialité sont maintenues.


## V16.2 — 30 décembre 2026
80/100, NON QUALIFIÉ. Corrections fondées sur preuves :
- `src/css/style.css` : fil d'Ariane de #66778e (3,93:1) vers le jeton --muted ; bouton Contact actif illisible (texte et fond identiques sur capture), texte et indicateur blancs, contrôlés à 390/1440 FR/EN.
- `demos/assets/labs.css` : #687991 (3,82:1) et #66778b (3,95:1) vers #526176 ; icônes texte ScanGUI de #4479a9 (4,0:1) à #315d86.
- `demos/assets/playground.css` : texte introductif #5b718b (4,32:1) vers #526176.
- `src/js/budget-cuclm-updated.js` : libellés de secteur hors cadre sur capture ; pourcentage dans le secteur, noms conservés dans la légende et au survol. Aucun changement de valeurs ni des filtres.
- `tests/check-final.py` : autorisations strictement ciblées des remplacements CSS ci-dessus, afin de garder la comparaison des octets. `tests/check-publication.py` : manifest et vérification des références de la copie publique candidate.
Aucun autre fichier de production changé ; moteurs, CV, HTML, ressources, URL, contenus professionnels et direction générale conservés.

- Firefox 153.0, matrice des pages sur V16.1 : 288/288 contrôles de largeur réussis (sur 288 prévus), 36 URL distinctes, 8 largeurs abordées. Pas une mesure du zoom navigateur ni un appareil physique.
- Firefox, candidat CSP via en-tête HTTP local : 40/40 contrôles réussis, dont 16 scénarios nominaux de démonstration FR/EN et six scénarios de toucher émulé. Sans CSP : 40/40 contrôles réussis, mêmes scénarios. Le statut des autres interactions est dans les journaux.
- Firefox sur V16.2 après corrections : 46/46 contrôles complémentaires réussis, notamment clavier, retour de copie, PDF HTTP et disposition sur échantillon, selon firefox-extra.jsonl.
- axe-core 4.10.3, règles étiquetées WCAG 2 A/AA, 2.1 A/AA et 2.2 AA, Firefox 1440 px : avant 46 états, 42 avec violation, 120 occurrences de nœuds en contraste insuffisant ; après première correction 8 occurrences restantes ; après retest ciblé ScanGUI, cumul de 46 états, 0 avec violation, 0 occurrences, 42 états demandant vérification manuelle (incomplete), 0 erreurs d'exécution. Un état correspond à une page ou à un panneau visible du laboratoire, et les occurrences ne sont pas des défauts uniques.
- Qt Chrome 83 : 8 scénarios clavier natifs réussis (Tab, Entrée, Échap, flèches, Espace), événements isTrusted ; 2 arbres d'accessibilité d'accueil. Ce n'est pas Chromium récent ni un lecteur d'écran.
- Plotly 2.35.3 réel : quatre graphiques SVG, filtres, reset, dix marqueurs Leaflet, absence de Plotly simulée et quatre messages de repli, réussis avant/après sur Firefox. Distribution alternative vérifiée, CDN de production non obtenu. Tuiles externes bloquées intentionnellement en recette.
- 5 PDF, textes et liens conservés, titres présents, aucun balisage structurel ni MarkInfo ; 2 langues EN déclarées, 3 FR non déclarées ; sans dépassement de boîte géométrique de texte. Pas de certification PDF/UA.
- Liens externes : 8/12 réponses HEAD HTTP 200, 4 temporisations ; JS/CSS Leaflet téléchargés et SRI contrôlée. Pas de visite de service interne. Manifest de publication : 123 fichiers candidats, 55 HTML, 1225 références locales, 0 non résolue (manifest à reproduire).

Voir QUALIFICATION_FINALE.md, MATRICE_CONFORMITE.md, EVALUATION_FINALE.md, PUBLICATION.md et preuves-v16_2. Aucune conformité exhaustive ni publication.
