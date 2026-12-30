# Performance — V15 (30 décembre 2026)

Source V14 SHA-256 65627090f5d1f671a99dccded5e61bfe223a14102dcb102f3326987e4427847f, CRC valide. Analyse locale, sans déploiement. Node v24.24.0, Python 3, Pillow, lxml ; Chromium non exécutable. Les nombres sont des octets de fichiers locaux, **pas** des octets transférés ni des temps de rendu.

## Référence avant

V14 : 142 fichiers, 10 815 852 octets décompressés ; ZIP 9 656 272 octets. HTML 54 / 631 593 B ; CSS 6 / 125 790 B ; JS 9 / 108 871 B ; WASM 3 / 25 472 B ; vidéo MP4 6 / 291 286 B ; PDF 5 / 961 351 B ; PNG 15 / 8 201 686 B ; WebP 1 / 33 304 B. Les 6 dinosaures d'archives pèsent environ 5,7 Mo ; pp.png 1 111 529 B, pp_d.png 974 683 B. Ces anciens fichiers ne sont pas téléchargés sur l'accueil principal. Pas de police distante sur les pages principales.
Les six suites existantes passent avant modification.

## Optimisations et mesures après

Six posters 1280×720 : variantes WebP RGB sans perte, pixels décodés comparés octet par octet (Pillow ImageChops). PNG originaux conservés pour URLs anciennes et partage ; seules les références d'affichage changent.

| Poster | PNG B | WebP B |
|---|---:|---:|
| telemetry | 44847 | 17424 |
| scangui | 50904 | 16904 |
| embedded | 49251 | 15746 |
| mission | 44084 | 12606 |
| binary-log | 61128 | 23164 |
| driver | 55076 | 16660 |
| Total | 305290 | 102504 |

Les 32 occurrences img des 36 pages ont des dimensions ; le portrait principal déclare son ratio intrinsèque (1066×1600) et fetchpriority=high, les autres décodage async, lazy existant conservé. Avatar de contact conserve ses dimensions affichées (58×66). Vidéos preload=none (commandes, sources et posters conservés) ; le navigateur peut ignorer cette indication. Déplacement visuel non mesuré, changement de ratio de réservation à inspecter. Aucun MP4 réencodé (déjà petits), aucun PDF ni moteur modifié.

Calcul reproductible : HTML + fichiers CSS, JS, img et poster référencés distincts par page, sans cache, sans compression HTTP, sans compter l'attribut lazy comme transfert réalisé, sans média MP4 ni WASM chargé dynamiquement. L'image de partage n'est pas une ressource d'affichage. Exécuter `python3 tests/measure-resources.py /chemin/V14 .`.

| Page | V14 B | V15 B | Différence |
|---|---:|---:|---:|
| Accueil FR | 230595 | 166008 | -28,0 % |
| Accueil EN | 230405 | 165784 | -28,0 % |
| Catalogue FR | 407163 | 204893 | -49,7 % |
| Télémétrie FR | 139353 | 112253 | -19,4 % |
| Lab FR | 150364 | 151047 | +0,5 % |
| Tetris FR | 115976 | 116557 | +0,5 % |
| Neural FR | 124209 | 124743 | +0,4 % |

La taille de distribution augmente légèrement car les originaux et preuves sont conservés. Le gain concerne les ressources effectivement référencées. Les CSS restent bloquantes par conception pour conserver le rendu initial ; aucun framework ni build imposé ; scripts principaux defer. Pas de purge CSS sans couverture visuelle.

## Huit démonstrations

- STGS, MCPS, FIFO, LHBD, EDDS : calculs sur événements, pas de boucle permanente ; même moteur labs.wasm partagé, une seule requête lors du premier atelier WASM. Accès direct ScanGUI : 0 requête WASM ; passage à Bus : 1 ; changement supplémentaire : toujours 1. Test Node avec requêtes comptées.
- ScanGUI : maquette locale, pas d'appel au moteur à l'ouverture directe ; recherche sur quatre exemples, pas de virtualisation justifiée.
- Tetris : la boucle ne se reprogramme pas en pause, jeu terminé, onglet masqué ou avant init ; reprise explicite, temps de retour remis à zéro ; un seul callback en attente. Image du plateau comparée aux 200 cellules précédentes avant de repeindre ; métriques texte écrites seulement si changé ; file suivante reconstruite seulement sur changement. Formatter réutilisé. Le moteur, les actions et la cadence de simulation active restent inchangés.
- Neural : aucun callback continu à l'arrêt ; reprise d'entraînement et visibilité relancent un seul callback. Le pas d'entraînement reste à >100 ms, les opérations manuelles restent synchrones, texte seulement si changé. La sonde pointermove peut toujours redessiner fréquemment ; profil CPU réel requis avant modification supplémentaire.

Harnais Node enrichi : moteurs réels, DOM/canvas simulés, callbacks déclenchés explicitement, tests de pause/reprise et de chargement à la demande dans les deux langues. Il ne mesure pas FPS, durée CPU, mémoire ou INP. Aucun gain chiffré de temps ni de CPU revendiqué.

## Qualification navigateur

`tests/verify-responsive.py` réellement tenté avant et après avec Chromium système : sortie 2, binaire /usr/lib/chromium/chromium absent (127). Firefox et Lighthouse indisponibles. LCP, CLS, INP, réseau réel, accessibilité et captures : BLOQUÉ. Rejouer sur poste équipé : serveur HTTP local, mêmes conditions cache froid/chaud, navigation mobile et desktop, Lighthouse 3 essais par page et médiane, trace Performance de chaque jeu (actif/pause/masqué), contrôle visuel des images. Ne pas assimiler mesures laboratoire aux données de terrain. Objectifs du cahier des charges restent indicatifs.

## V16.1
Le moteur Qt/Chrome 83 a rendu le site mais n'est pas un environnement Lighthouse récent. Aucun score mobile/desktop, LCP, CLS ou INP mesuré. Les résultats de dimensions et captures ne sont pas des mesures de performance. Contrats de chargement différé et tests de ressources précédents réexécutés ; pas de changement de média ni de WASM.


## V16.2
Aucune nouvelle mesure Lighthouse ou Core Web Vitals ; l'installation Firefox ne fournit pas Lighthouse Chromium. Les temps d'exécution des tests ne sont pas des mesures de performance utilisateur. Aucun gain chiffré attribué ; conserver les mesures V15 et les objectifs non qualifiés.
