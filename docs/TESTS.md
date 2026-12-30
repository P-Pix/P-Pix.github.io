OK crc32 canonical vector
OK STGS wire format and 64-bit timestamp
OK STGS corruption rejected
OK STGS bounds enforced
OK LHBD frame big-endian and CRC
OK LHBD corruption rejected
OK EDDS frame little-endian and CRC
OK EDDS corruption rejected
OK MCPS session and permission checks
OK queue capacity FIFO and nonblocking try push
PASS 10 tests
OK Tetris: 7-bag/rotations/hold/drop/AI and board
OK Neural (1 hidden layers): test loss 0.748 -> 0.006, acc 1.00
OK Neural (2 hidden layers): test loss 0.726 -> 0.004, acc 1.00
PASS 2 WASM game engines

Tests exécutés avec Node. Contrôle statique des chemins locaux HTML : aucune cible manquante détectée avant les deux corrections textuelles. Aucun test navigateur, Lighthouse ou lien externe exécuté.

Contre-verification V5 : node demos/tests/verify.mjs (10/10) et node demos/tests/verify-games.mjs (2/2) executes a nouveau avant corrections lexicales HTML.

## V6 — exécution
OK crc32 canonical vector
OK STGS wire format and 64-bit timestamp
OK STGS corruption rejected
OK STGS bounds enforced
OK LHBD frame big-endian and CRC
OK LHBD corruption rejected
OK EDDS frame little-endian and CRC
OK EDDS corruption rejected
OK MCPS session and permission checks
OK queue capacity FIFO and nonblocking try push
PASS 10 tests
OK Tetris: 7-bag/rotations/hold/drop/AI and board
OK Neural (1 hidden layers): test loss 0.748 -> 0.006, acc 1.00
OK Neural (2 hidden layers): test loss 0.726 -> 0.004, acc 1.00
PASS 2 WASM game engines
CSS : analyse tinycss2 de premier niveau sans erreur. Chromium headless : tentative de capture avant modification, délai dépassé, aucune image produite. Aucun contrôle visuel ni Lighthouse. Tous les fichiers d'origine hors CSS et documentation sont inchangés.

## V7
- node demos/tests/verify.mjs : PASS 10 tests.
- node demos/tests/verify-games.mjs : PASS 2 WASM game engines.
- Contrôle statique des chemins et fragments de l'accueil : aucune cible manquante.
- CSS : analyse tinycss2 premier niveau sans erreur.
- Comparaison binaire V6 avant mise à jour des rapports : seuls index.html et src/css/style.css modifiés.
- Chromium headless : aucune capture produite ; rendu et responsive non validés.

## V8
- `node demos/tests/verify.mjs` : PASS 10 tests.
- `node demos/tests/verify-games.mjs` : PASS 2 WASM game engines.
- BeautifulSoup : liens locaux et fragments de la page professionnelle présents, identifiants uniques.
- tinycss2 : aucune erreur de premier niveau.
- Comparaison binaire avant mise à jour documentaire : seuls la page professionnelle et le CSS diffèrent de V7.
- Chromium headless : aucune capture produite dans le délai de 8 secondes ; rendu non validé.
- Ces tests portent sur le portfolio, pas sur les logiciels professionnels décrits.

## V9
- `node demos/tests/verify.mjs` : PASS 10 tests.
- `node demos/tests/verify-games.mjs` : PASS 2 WASM game engines.
- BeautifulSoup : identifiants uniques, liens, ressources et fragments locaux des neuf pages sans erreur.
- tinycss2 : aucune erreur de syntaxe au premier niveau (pas de validation complète des propriétés).
- Comparaison binaire V8 : seuls neuf HTML et CSS modifiés avant documentation.
- Chromium headless : délai dépassé, aucune capture ; pas de validation visuelle.
- Git ls-remote GitHub : résolution DNS impossible ; sources natives non revérifiées.


## V10
V10 : avant/après node demos/tests/verify.mjs (10/10), node demos/tests/verify-games.mjs (2 moteurs). sh demos/engine/build.sh et sh demos/engine/build-games.sh : succès, binaires identiques à V9. node --check sur les trois scripts : succès. BeautifulSoup : liens locaux et IDs uniques des trois pages. Chromium headless HTTP : timeout 124, aucune capture. Aucun test interactif navigateur ni compilation des applications natives.

## V11
Avant et après : node demos/tests/verify.mjs (10/10), node demos/tests/verify-games.mjs (2/2). PDF Full Stack : pdfinfo (1 page), rendu PNG inspecté. Pas de compilation nécessaire : moteurs inchangés. Contrôle statique des ressources locales HTML. Pas de test utilisateur ni de mesure navigateur.

## V12
Node demos/tests/verify.mjs : 10/10 ; demos/tests/verify-games.mjs : 2/2. Contrôle statique des ressources locales et comparaison binaire des CPP/WASM/PDF. Aucun essai navigateur ni test utilisateur.

## V12 FINAL — 29/12/2026
Environnement : Node v24.24.0, Python 3.12/lxml, PyMuPDF, Playwright. Référence V12 originale, copie de travail distincte.

| Contrôle | Avant | Après | Résultat et portée |
|---|---|---|---|
| unzip -t sur source | Code 0 | ZIP reconstruit puis re-décompressé (voir livraison) | CRC |
| node demos/tests/verify.mjs | PASS 10 tests | PASS 10 tests | Protocoles/CRC, session, FIFO |
| node demos/tests/verify-games.mjs | PASS 2 WASM game engines | PASS 2 WASM game engines | Tetris et réseau (1 et 2 couches) |
| node --check sur 4 scripts JS modifiés | — | Code 0 | Syntaxe uniquement |
| python3 tests/check-i18n.py | 14 EN synthétiques (audit) | 52 HTML, 17 paires, 1180 références locales, 235 fragments, zéro défaut détecté | Liens, ID, canonical/hreflang, attributs, parité des sections (statique) |
| node demos/tests/verify-i18n.mjs | Non existant | PASS FR et EN | Harnais DOM/Canvas simulés, les véritables trois binaires WASM et scripts sont exécutés. 6 panneaux + Tetris + Neural par langue, 3 erreurs fetch HTTP simulées par langue, sélecteur query/hash en FR/EN |
| CV par PyMuPDF | 2 FR de candidature + 1 FR ancien | 4 CV de candidature + ancien FR ; texte de 2698/1826 caractères pour nouveaux CV EN ; 8/5 liens | Un PDF A4 par cible, rendu EN inspecté, dates et coordonnées comparées ; URL externes non visitées |
| SHA-256 / comparaisons octets | 127 fichiers source | aucun fichier d'origine supprimé ; moteurs C++/WASM, scripts build, images, vidéos et PDF FR identiques | Conservation |
| Playwright Chromium | Binaire absent | Échec de lancement | BLOQUÉ : /usr/lib/chromium/chromium introuvable ; aucune capture web, aucun test réel Canvas/interaction/clavier/zoom |

Les scénarios de tests du harnais ne sont pas des tests E2E navigateur. Ils ne mesurent ni rendu, ni performance, ni accessibilité. Détails et commandes dans docs/INTERNATIONALISATION.md. Les tests précédents de l'historique ne sont pas comptés comme de nouvelles exécutions. 

## V13 — 29/12/2026

| Contrôle | Avant V12 FINAL | Après V13 | Portée |
|---|---|---|---|
| `node demos/tests/verify.mjs` | PASS 10 | PASS 10 | Moteur protocole et FIFO |
| `node demos/tests/verify-games.mjs` | PASS 2 moteurs | PASS 2 moteurs | Tetris et Neural WASM |
| `node demos/tests/verify-i18n.mjs` | PASS FR et EN | PASS FR et EN | Les 8 ateliers, chemins d'erreur, sélecteur query/hash : DOM simulé |
| `python3 tests/check-i18n.py` | 0 défaut | 0 défaut | 52 HTML, 17 paires, 1180 références et 235 fragments |
| `python3 tests/check-responsive.py` | Non existant | PASS 34 pages, 24 blocs focusables | Analyse structurelle statique (pas de mesures CSS) |
| `node --check src/js/script.js` | — | Code 0 | Syntaxe du changement de seuil |
| `python3 -m py_compile tests/verify-responsive.py` | — | Code 0 | Syntaxe du script de test |
| Playwright avec Chromium système | BLOQUÉ sortie 2 | BLOQUÉ sortie 2 | Cible /usr/lib/chromium/chromium absente, processus 127. 0 capture, 0 vérification E2E |
| Comparaison SHA-256 | 135 fichiers source | Aucun supprimé ; 35 protégés identiques | Moteurs, scripts lab, médias et anciens/nouveaux PDF intacts |

Méthode et reprise de tests : docs/RESPONSIVE.md. Les tests de laboratoire ne constituent pas une mesure d'ergonomie mobile ; aucune simulation de zoom n'a été exécutée dans le navigateur. Les captures n'ont pas pu être produites. Pas de nouvelles mesures Lighthouse, ni vérification réseau des liens externes, ni compilation de moteurs inchangés.

## V13.1 — complément orchestration IA
- `node demos/tests/verify.mjs` : PASS 10.
- `node demos/tests/verify-games.mjs` : PASS 2 moteurs.
- `node demos/tests/verify-i18n.mjs` : PASS 8 ateliers, chemins d'erreur et sélecteur dans les deux langues (DOM simulé).
- `python3 tests/check-i18n.py` : 54 HTML ; 18 paires ; 1218 références locales ; 241 fragments ; 0 défaut détecté.
- `python3 tests/check-responsive.py` : PASS 36 pages, 24 blocs techniques focusables.
- `python3 -m py_compile tests/verify-responsive.py` : code 0.
- Playwright/Chromium système : sortie 2, binaire cible absent ; pas de rendu, capture ou mesure de zoom.

## V14
- Avant : verify.mjs 10/10, verify-games.mjs 2 moteurs, verify-i18n.mjs FR/EN 8 ateliers + 3 échecs de chargement par langue + sélecteur. check-i18n.py 54 HTML, 18 paires, 1218 références, 241 fragments, zéro défaut ; check-responsive.py 36 pages, 24 blocs.
- Après : mêmes suites réussies ; verify-i18n.mjs enrichi de l'absence de raccourci global Tetris, action sur plateau et sonde Neural ; ce sont des tests Node avec moteurs réels et DOM/Canvas simulés.
- python3 tests/check-accessibility.py : 36 pages, 1068 liens/contrôles, 50 champs, 12 onglets, 8 canvas, 32 images, 14 liens PDF, 12 vidéos, zéro défaut structurel détecté.
- node --check : script.js, labs.js, tetris.js, neural.js OK.
- pdfinfo/pdftotext/PyMuPDF : cinq PDF lisibles textuellement, non balisés ; ffprobe : six MP4 sans audio.
- tests/verify-responsive.py réellement tenté : BLOCKED, sortie 2 (Chromium cible absent, processus 127). Aucun test réel de viewport, de zoom, clavier, lecteur d'écran, axe, Lighthouse ou Pa11y. Voir ACCESSIBILITE.md et RESPONSIVE.md.

## V15 — 30 décembre 2026
| Contrôle | Résultat |
|---|---|
| node demos/tests/verify.mjs | PASS : 10 scénarios avant/après |
| node demos/tests/verify-games.mjs | PASS : 2 moteurs avant/après |
| node demos/tests/verify-i18n.mjs | PASS : huit ateliers FR/EN, erreurs et sélecteur ; enrichi sur chargement différé et pause/visibilité |
| python3 tests/check-i18n.py | PASS : 55 HTML, 18 paires, 1225 références locales, 242 fragments, zéro défaut détecté |
| python3 tests/check-responsive.py | PASS statique : 36 pages, 24 blocs |
| python3 tests/check-accessibility.py | PASS statique : 36 pages, zéro défaut structurel détecté |
| python3 tests/check-v15.py | PASS : SEO, équivalence des pixels des posters, HTTP local et MIME sur 107 fichiers |
| node tests/verify-legacy-security.mjs | PASS : 3 fonctions d'encodage/recherche |
| tests/verify-responsive.py avant/après | BLOQUÉ : sortie 2, binaire Chromium cible absent (127) |

Les mesures de poids sont des mesures de fichiers, pas de réseau ni de rendu. Pas de Lighthouse, INP terrain, lecteur d'écran, clavier réel ou test CDN. Les tests Node n'exécutent pas de CSP. Voir les trois rapports V15 pour les méthodes, limites et risques.

## V16 — campagne finale
- Huit suites initiales avant/après : code 0 chacune (logs baseline.log et after.log).
- Nouvelle suite verify-budget.mjs : code 0, quatre contrats de tracé pour tous filtres/modes et absence/rejet de Plotly (stub, pas de rendu).
- Nouvelle suite check-final.py avec ZIP V15 : conservation, PDF, HTTPS, liens et dépistage de secrets ; 159 anciens fichiers présents, 63 protégés identiques, 5 PDF extractibles, 79 sources examinées (4 signatures, 0 match).
- Trois tentatives Chromium avant/après et --csp : sortie 2 (127), zéro viewport/interaction/capture ; logs conservés. Firefox, Lighthouse, lecteur d'écran indisponibles ou non exécutés. Test syntaxique du runner réussi.
- Rendu des quatre CV principaux avec PyMuPDF et inspection du montage : une page chacun, pas de coupure manifeste ; aucun des cinq PDF n'est balisé. Pas de test des destinations externes.
- Syntaxe de tous scripts JS/mjs réussie. Logs de requalification de la copie de livraison : docs/preuves-v16/final.log (résultats du contenu de livraison, voir contrôle final).

## V16.1
- Les dix suites existantes sont passées sur le candidat, preuves ten-suites.log ; check-final compare V16 et tolère uniquement la substitution CSS de centrage exacte.
- Tests supplémentaires check-v16-1.py : 10 destinations PDF locales, 8 externes HTTPS et 5 contact (syntaxe), appels DOM compatibles.
- Qt WebEngine 5.15.2 / Chrome 83 : 288 mesures exactes avant et 288 après (2 réponses de resize désynchronisées, exclues et rejouées), 0 débordement global >1 px. 8 paysage et 24 zoom avant, 16 démos après, deux menus/FR-EN testés au moyen d'événements programmatiques, 5 contrastes calculés par langue. Captures/JSONL/logs/runner dans preuves-v16_1. Pas de vrai tactile ni navigation clavier physique.
- CSP locale : 6 échecs (3 moteurs × FR/EN), compilation interdite. Politique non activée.
- CDN Plotly non récupéré ; aucun Lighthouse ni navigateur récent. Aucune certification RGAA/WCAG.


## V16.2
Les onze suites sont relancées sur la source puis le ZIP réextrait ; voir eleven-suites.log et eleven-suites-after.log, ainsi que le contrôle supplémentaire de manifest. Les preuves navigateur ne sont pas des suites Node. 
- Firefox 153.0, matrice des pages sur V16.1 : 288/288 contrôles de largeur réussis (sur 288 prévus), 36 URL distinctes, 8 largeurs abordées. Pas une mesure du zoom navigateur ni un appareil physique.
- Firefox, candidat CSP via en-tête HTTP local : 40/40 contrôles réussis, dont 16 scénarios nominaux de démonstration FR/EN et six scénarios de toucher émulé. Sans CSP : 40/40 contrôles réussis, mêmes scénarios. Le statut des autres interactions est dans les journaux.
- Firefox sur V16.2 après corrections : 46/46 contrôles complémentaires réussis, notamment clavier, retour de copie, PDF HTTP et disposition sur échantillon, selon firefox-extra.jsonl.
- axe-core 4.10.3, règles étiquetées WCAG 2 A/AA, 2.1 A/AA et 2.2 AA, Firefox 1440 px : avant 46 états, 42 avec violation, 120 occurrences de nœuds en contraste insuffisant ; après première correction 8 occurrences restantes ; après retest ciblé ScanGUI, cumul de 46 états, 0 avec violation, 0 occurrences, 42 états demandant vérification manuelle (incomplete), 0 erreurs d'exécution. Un état correspond à une page ou à un panneau visible du laboratoire, et les occurrences ne sont pas des défauts uniques.
- Qt Chrome 83 : 8 scénarios clavier natifs réussis (Tab, Entrée, Échap, flèches, Espace), événements isTrusted ; 2 arbres d'accessibilité d'accueil. Ce n'est pas Chromium récent ni un lecteur d'écran.
- Plotly 2.35.3 réel : quatre graphiques SVG, filtres, reset, dix marqueurs Leaflet, absence de Plotly simulée et quatre messages de repli, réussis avant/après sur Firefox. Distribution alternative vérifiée, CDN de production non obtenu. Tuiles externes bloquées intentionnellement en recette.
- 5 PDF, textes et liens conservés, titres présents, aucun balisage structurel ni MarkInfo ; 2 langues EN déclarées, 3 FR non déclarées ; sans dépassement de boîte géométrique de texte. Pas de certification PDF/UA.
- Liens externes : 8/12 réponses HEAD HTTP 200, 4 temporisations ; JS/CSS Leaflet téléchargés et SRI contrôlée. Pas de visite de service interne. Manifest de publication : 123 fichiers candidats, 55 HTML, 1225 références locales, 0 non résolue (manifest à reproduire).

Les scripts de recette reproductibles et journaux bruts sont conservés dans preuves-v16_2/runner ; les bibliothèques téléchargées pour test ne sont pas intégrées dans le site. Les tests CSP ne sont pas la CSP de production. Les résultats axe incomplete exigent un contrôle manuel.
