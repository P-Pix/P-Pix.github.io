# Preuves privées V16.1
À ne pas publier avec le site. Les captures sont du viewport réel, pas des maquettes ni des pages entières.
- Fichiers PNG numérotés : V16 avant, 36 pages × 390/1440, plus les 16 ateliers à 390.
- final-*.png : V16.1 après correction ; deux captures de redimensionnement sont désynchronisées (IDs 10 et 54), remplacées par recheck-*.png.
- after-*.png : scénarios DOM, dont CSP volontairement en échec ; retest-*.png : Neural réessayé (erreur de variable du runner, non du site).
- qt-results.jsonl : 336 observations avant ; qt-after.jsonl : 288 après (2 tailles désynchronisées), qt-recheck.jsonl : 2 reprises exactes.
- qt-functional.jsonl, qt-neural.jsonl : résultat de scénarios ; les 2 lignes sans ID (rectangle canvas Neural) sont invalides en tant que verdict et remplacées par le fichier de reprise.
- Logs Qt : console, chargements et erreurs, aucun score Lighthouse.
- ten-suites.log, additional.log : tests locaux du candidat.
- runner/ : copies exactes des scripts temporaires utilisés. Le serveur est lancé dans le même environnement que Qt, sur localhost uniquement. Préparer PORTFOLIO_ROOT (racine extraite) et PORTFOLIO_EVIDENCE (répertoire vide), lancer le serveur associé puis Slicer 5.12.4 avec QT_QPA_PLATFORM=offscreen, QT_QUICK_BACKEND=software, QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt5/plugins/platforms, options --no-main-window --no-splash --no-modules --python-script SCRIPT. Ports 8768 à 8772. Cette solution de secours utilise Chrome 83, sandbox désactivée par Slicer : exclusivement fichiers locaux de confiance, pas navigation externe. Les scripts sont des outils de recette facultatifs, pas une dépendance du site.
