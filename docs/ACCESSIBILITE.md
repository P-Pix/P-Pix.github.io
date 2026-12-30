# Accessibilité — V14 (29 décembre 2026)

Source : Portfolio_Guillaume_Lemonnier_V13_1.zip (SHA-256 b1a2863e7894494ddbd3e8ee513bb6135bfe44095fe9e532734c28772a560a7d ; CRC source valide, 140 fichiers). Périmètre : 36 pages principales, 18 paires dont orchestration IA, six panneaux de laboratoire et deux jeux par langue. Les 18 pages FR historiques sont conservées sans refonte. Références : [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [RGAA](https://accessibilite.numerique.gouv.fr/). Les contrôles sont ciblés et non exhaustifs ; ils ne constituent ni un audit réglementaire ni une déclaration de conformité.

## Constats, corrections et preuves

| Critères WCAG à examiner / composant | Attendu | État V13.1 et correction V14 | Preuve / résultat | Statut et reste |
|---|---|---|---|---|
| 1.3.1, 2.4.1, 2.4.6, 3.1.1 — 36 pages | Un main, titres cohérents, langue explicite, lien d'évitement | 36 destinations main non focusables : ajout de tabindex=-1 ; séparateurs de fil d'Ariane décoratifs masqués ; liens de projet incorrectement déclarés page courante dans le lab corrigés | check-accessibility.py : 36 pages, H1 unique, pas de saut de niveau détecté, ID uniques, liens d'évitement et référence ARIA résolue | VALIDÉ statiquement ; vérifier parcours au lecteur d'écran et activation des ancres |
| 2.1.1, 2.1.2, 2.4.3, 2.4.7, 2.4.11 — navigation FR/EN, mobile | Navigation clavier, focus visible et non recouvert | Focus réorienté vers bouton visible lors de fermeture du menu et changement de seuil ; Échap conservé ; natifs FR/EN inchangés ; anneau bicolore et marge desktop ; forced-colors | Lecture CSS/JS, test Node pour liens et query/hash | PARTIEL ; Tab/Shift+Tab, Échap, focus non masqué et sans JS réels ouverts |
| 1.4.3, 1.4.11, 1.4.1 — textes et commandes | 4,5:1 texte courant, 3:1 graphismes/limites nécessaires | Contrastes faibles de libellés historiques du lab, bordures de champs et états de file ; teintes foncées, bordures plus foncées, état sélectionné souligné et couleur + texte | Calculs sur couleurs CSS ci-dessous | STATIQUE, pas d'échantillonnage rendu/complet, états hover/disabled et transparences à vérifier |
| 1.1.1 — images, diagrammes pro et personnels | Alternatives utiles et graphique lisible sans couleur | 32 occurrences img avec alt (vides si décoratives) ; poster de six fiches nommé selon la démo ; schémas déjà en listes HTML, courts résumés ; descriptions canvas reliées | Contrat HTML, revue de structure ; aucune image remplacée | PARTIEL ; pertinence des alt et des captures à valider visuellement |
| 1.2.1, 2.2.2 — six vidéos originales × deux langues | Alternative au contenu vidéo seul, commandes disponibles | ffprobe : 6 fichiers, uniquement flux vidéo (pas de piste audio) ; controls, absence autoplay ; descriptions associées au résumé existant et légende, indication de vidéo muette | 12 balises, test structurel ; flux vérifiés | PARTIEL ; transcriptions visuelles exhaustives et adéquation exacte des résumés non vérifiées |
| 3.3.2, 4.1.2, 4.1.3 — champs et résultats | Noms accessibles, erreurs et résultats annoncés | 50 champs avec label ; statut CRC visible et annoncé, ScanGUI annonce le nombre/source plutôt que tout le catalogue ; journal MCPS garde les entrées ajoutées et limite à 80 ; copie prépare région status dès initialisation ; onglets roving tabindex + Home/End + flèches | DOM Node, 1068 liens/boutons nommés structurellement, 12 onglets | PARTIEL ; annonces réellement perçues, erreurs natives et lecture au clavier non testées |
| 2.2.2, 2.1.4 — Tetris | Pas de raccourcis à caractère unique globaux ; contrôle du mouvement | Raccourcis limités au plateau focusable ; Tab non intercepté ; boutons tactiles conservés ; pause initiale si reduced-motion ; fin de partie annoncée une fois même en mode manuel ; lettres de pièces contrastées | Node réel WASM + DOM simulé : hors du plateau Espace n'agit pas, plateau Espace agit ; moteurs identiques | PARTIEL ; jeu graphique non équivalent pour utilisateur aveugle, pas de lecteur d'écran réel |
| 1.1.1, 1.4.1, 2.1.1 — Neural | Alternative à pointer/hover et couleur | X/Y existants, nouveau bouton Sonder la probabilité FR/EN et annonce P(B) ; classe A cercle, B carré ; connexions négatives en tirets ; perte d'entraînement actuelle en texte ; champs X/Y requis | Node : ajout et sonde effectués dans chaque langue ; palette de rendu ajustée, aucune modification modèle | PARTIEL ; carte spatiale et flux complet des poids non restitués textuellement ; rendu non observé |
| 2.3.1, 2.2.2 — animations | Réduction du mouvement et contrôle | Règles CSS reduced-motion préexistantes conservées ; démarrage Tetris en pause si préférence, Neural démarre déjà sans entraînement ; contrôles pause et vidéo maintenus | Revue statique du code ; Node ne simule pas cette préférence | PARTIEL ; clignotements, animations et zoom réels à observer |
| PDF — liens / format / langue | Fichier téléchargeable, texte lisible, ordre de lecture, balisage | Les cinq PDF inchangés ; 14 liens principaux indiquent format et langue ; texte extractible ; aucun document balisé | pdfinfo, pdftotext et PyMuPDF (ci-dessous) | PARTIEL ; PDF/UA, ordre de lecture, lecteur d'écran et validité externe non établis |

## Mesures de contraste calculées (couleurs déclarées, pas pixels du navigateur)

Rapport (Lclair + 0,05) / (Lsombre + 0,05), linéarisation sRGB. Les choix conservent les tons pétrole/ivoire. Les valeurs sont arrondies.

| Cible (exemple) | V13.1 | V14 |
|---|---:|---:|
| Métrique, texte sur blanc | #77879a : 3,67:1 | #465c5c : 7,13:1 |
| Résumé moteur, texte sur ivoire #f0eee7 | #8794a3 : 2,66:1 | #465c5c : 6,14:1 |
| Stat jeu sur #f5f8fc | #73869c : 3,51:1 | #465c5c : 6,69:1 |
| Texte sur onglet sélectionné #e0e9e2 | — | #465c5c : 5,74:1 |
| Bordure de champ sur blanc | — | #607976 : 4,67:1 |
| Focus extérieur sur blanc | — | #00645e : 7,04:1 |
| Texte blanc sur section pétrole #132f32 | 14,19:1 | inchangé |

Le tiret signifie non mesuré avant. Les couleurs déclarées ne suffisent pas à établir l'intégralité des contrastes effectifs, notamment l'anneau avec les arrière-plans réels, la visualisation canvas, les états et les médias.

## PDF et vidéos

| Fichier | Pages | Caractères extraits (pdftotext, wc -m) | Annotations lien | Tagged |
|---|---:|---:|---:|---|
| cv-cpp-linux.pdf | 1 | 2844 | 7 | non |
| cv-cpp-linux-en.pdf | 1 | 2707 | 8 | non |
| cv-fullstack.pdf | 1 | 1857 | 3 | non |
| cv-fullstack-en.pdf | 1 | 1836 | 5 | non |
| cv.pdf (historique) | 2 | 6435 | 0 | non |

Tous A4, non chiffrés, texte extrait sur toutes les pages. Le texte sélectionnable est étayé par extraction, mais sélection réelle, ordre de lecture, balisage et destinations externes ne sont pas certifiés. Les pages Parcours FR/EN fournissent une présentation HTML du parcours, pas un duplicata exhaustif du CV. La correction PDF/UA requiert la source de mise en page et une qualification spécialisée ; documents conservés sans changement professionnel. Les six MP4 ont été inspectés avec ffprobe : aucun flux audio, pas de sous-titres audio nécessaires ; alternative complète aux informations visuelles à qualifier.

## Démonstrations — scénarios vérifiés et limitations

Les moteurs C++/WASM sont strictement inchangés. STGS valide/corrompue/restaurée, MCPS session/permissions/commandes, FIFO production/consommation, LHBD et EDDS CRC, ScanGUI recherche/modes, Tetris commandes/IA, Neural entraînement/ajout/sonde sont testés par le harnais existant enrichi. Les trois chemins d'erreur de chargement sont simulés par langue. Il ne s'agit pas de tests avec technologie d'assistance. Les données de métriques sont consultables ; pas d'aria-live sur les mesures frame-by-frame pour éviter les annonces permanentes. Les visualisations complexes ne possèdent pas une alternative spatiale exhaustive.

## Reproduction et réserves

```sh
node demos/tests/verify.mjs
node demos/tests/verify-games.mjs
node demos/tests/verify-i18n.mjs
python3 tests/check-i18n.py
python3 tests/check-responsive.py
python3 tests/check-accessibility.py
python3 tests/verify-responsive.py --root . --output /chemin/preuves --chromium /usr/bin/chromium
```

La dernière commande a réellement été tentée : sortie 2 (BLOCKED), processus Chromium 127, /usr/lib/chromium/chromium absent. Aucun viewport, capture, clavier réel ou zoom n'a été exécuté. Axe-core, Lighthouse Accessibility, Pa11y, validateur HTML normatif et lecteur d'écran non exécutés : aucun navigateur opérationnel ni environnement d'assistance validé. La vérification HTML avec lxml n'est pas une validation normative. Aucun score RGAA/WCAG calculé. Reprendre sur Chromium/Firefox opérationnels, les huit largeurs V13 et 125/150/200 % de zoom, tactile physique, focus/lecture clavier (dont menu, onglets, code, Tetris), NVDA/VoiceOver, contraste calculé sur styles effectifs et audit des critères applicables. Les médias originaux, historiques FR, liens externes et autorisation professionnelle restent des réserves antérieures. V14 livrée avec qualification partielle ; V15 ensuite, V16 uniquement avec bilan des réserves.

## V16.1 — preuves réelles complémentaires
Contrastes calculés sur l'accueil FR/EN : H1 14,19:1 ; introduction 9,47:1 ; CTA principal 9,47:1 ; premier lien navigation 6,80:1 ; lien contexte 10,25:1. Échantillon de couleurs CSS calculées, fond uni identifié, pas mesure exhaustive de tous états. Menu mobile ouvert et Échap synthétique restaure focus dans les deux langues. Tetris reçoit Space synthétique sur plateau focalisé, pause opérationnelle ; Neural step et ajout après reprise, canvas 317×319 CSS px. Pas de lecteur d'écran, axe, tabulation native exhaustive ou PDF balisé. Les cinq PDF extractibles restent intacts ; 10 cibles internes d'annotations existent. RGAA 4.1.2/WCAG 2.2 AA non certifiés.


## V16.2
Firefox 153 opérationnel. Axe-core 4.10.3 : 46 états avant, 120 occurrences de contraste insuffisant ; 46 états après, 0 occurrences signalées et 42 états incomplets. Contrastes effectivement rendus : 3,93:1 fil d'Ariane, 3,82 et 3,95:1 laboratoire, 4,32:1 introductions jeux ; les trois styles ont été corrigés. Le contrôle complémentaire a identifié puis corrigé les icônes ScanGUI (4:1) ; le retest ciblé des deux états ne relève plus de violation automatisée. Le bouton Contact actif était invisible sur capture ; texte et indicateur blancs, retest de contraste et de capture à 390/1440 FR/EN. Contrôle automatisé limité aux règles sélectionnées, pas de taux RGAA/WCAG. Clavier avec isTrusted Qt/Firefox (Tab, Enter, Escape, flèches, espace), échantillon bilingue. Arbre AX réel des deux accueils, pas un lecteur d'écran. Tactile émulé Firefox, pas un terminal physique. Cinq PDF non balisés (aucun StructTreeRoot ni MarkInfo), trois FR sans Lang, texte sélectionnable, aucune boîte de texte hors page, taille minimale 8 pt sur quatre documents, 10,5 pt sur CV Full Stack FR. Préservés à l'identique ; balisage, ordre de lecture et lecteur d'écran restent à faire. Les résultats incomplete et les visualisations graphiques demandent vérification manuelle. Voir preuves-v16_2/axe-*.jsonl, native*.jsonl, firefox-extra.jsonl et pdf-structure.json.
