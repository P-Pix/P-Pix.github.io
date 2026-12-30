# SEO — V15 (30 décembre 2026)

Périmètre 18 paires (36 pages). URL de référence héritée : https://p-pix.github.io/ ; aucun déploiement ni contrôle d'indexation effectué. Références officielles : [Google, variantes linguistiques](https://developers.google.com/search/docs/specialty/international/localized-versions), [GitHub Pages, 404](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-custom-404-page-for-your-github-pages-site).

## État initial et changements

- V14 possédait les canoniques, lang, hreflang, favicon et Open Graph ; tous les visuels de partage renvoyaient au portrait WebP vertical ; absence de sitemap, robots, 404 et données structurées.
- 36 titres et descriptions distincts : différenciation FR/EN de Contact, Tetris et Neural ; descriptions ciblées de l'accueil, parcours, études professionnelles et projets Neural/Tetris, sans faits nouveaux. Titres, descriptions et URL OG synchronisés avec la page.
- Image OG absolue JPEG du portrait existant (1066×1600, conversion sans recadrage ; pas de nouveau visuel inventé) ; pour les six fiches dotées d'un poster, PNG original 1280×720. Dimensions, type MIME, alt, nom du site et twitter:card ajoutés. Portrait vertical : aperçu LinkedIn susceptible de recadrage, test réel restant.
- ProfilePage/Person JSON-LD sur les deux accueils : nom, métier déjà public, site, portrait et profils GitHub et LinkedIn existants ; aucune coordonnée, note, employeur ou qualification ajoutée.
- Sitemap XML 36 URL absolues canoniques, alternatives fr/en réciproques. Robots autorise le crawl et référence le sitemap. Les 18 pages FR historiques reçoivent noindex, follow : décision réversible de garder leurs URL accessibles sans orienter la recherche de recrutement vers elles. Le robot doit les lire pour interpréter noindex. Aucun blocage robots de CSS ou WASM.
- 404 bilingue, liens racine utilisables même depuis un chemin inexistant, navigation vers accueil et projets ; noindex. .nojekyll pour publication statique depuis racine. Le statut HTTP 404 personnalisé dépend de GitHub Pages et n'a pas été vérifié en production.
- Maillage existant conservé : accueil vers réalisations, CV, laboratoire, orchestration, contact ; fiches vers études et ateliers. Aucun ajout répétitif ; les 18 paires et leurs ancres restent disponibles.

## Vérifications

`tests/check-v15.py` : 36 entrées distinctes, alternates du sitemap égaux aux alternates HTML, titres/descriptions distincts, images OG présentes et leurs dimensions exactes, 2 JSON-LD parsables, favicon, noindex des pages non principales, absence de script de CDN sur les 36 pages. `tests/check-i18n.py` : 55 HTML (dont nouvelle 404), 18 paires, 1225 références locales, 242 fragments, zéro défaut détecté.

Validation structurelle uniquement : pas de Search Console, outil LinkedIn Post Inspector, test de résultats enrichis, trafic ni classement mesurés. Vérifier URL de production, partage réel et indexation après autorisation. Aucune promesse de position Google.

## V16.1
Contrôles existants 36 canoniques, 18 paires, 36 entrées sitemap et liens locaux réussis. Aucune modification SEO. Indexation, rendu LinkedIn et disponibilité des destinations externes non démontrés ; tentative d'accès sans preuve de contenu distant. Aucun déploiement.


## V16.2
Huit réponses HEAD 200 sur douze URL externes principales (dont six liens GitHub/LinkedIn et deux ressources Leaflet) ; quatre temporisations, pas de conclusion sur leur disponibilité universelle. Détails et URL dans preuves-v16_2/external.jsonl. Aucune modification du SEO, de l'origine canonique, ni indexation ou partage en production vérifiés.
