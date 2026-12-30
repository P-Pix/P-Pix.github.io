# Évaluation finale V16 — 30 décembre 2026

Appréciation experte de la qualité **observable dans les sources, PDF et tests**. Ce n'est ni une mesure de satisfaction ni une note de conformité. Les points non démontrés ne sont pas attribués. La pondération ci-dessous est celle de la demande V16, différente de celle du cahier initial.

| Domaine | Note | Justification des points non attribués |
|---|---:|---|
| Direction artistique | 9/15 | CSS éditorial partagé, pétrole/ivoire, asymétrie, médias réels ; 6 points retenus faute de rendu, états et comparaison visuelle. |
| Qualité éditoriale | 8/10 | Accueil concis, études développées et titres précis ; 2 points pour répétitions catalogue/fiches, tournures et relecture linguistique indépendante non réalisées. |
| Positionnement | 9/10 | C/C++/Full Stack identifié en titre, expérience distincte des projets ; 1 point : preuves C pur moins nombreuses, pas de CV C autonome. |
| Expérience professionnelle | 8/10 | Deux cas anonymisés, responsabilités, architecture et maintenance ; 2 points pour absence de preuves professionnelles exportables et autorisation non confirmée. |
| Projets personnels | 8/10 | Huit études détaillées, liens, limites, architectures ; 2 points pour sources natives non recompilées et capture GTK absente. |
| Laboratoire | 8/10 | 10 scénarios, 2 moteurs, 8 ateliers FR/EN et erreurs testés ; 2 points : DOM/canvas simulés, pas de recette E2E ou tactile. |
| Internationalisation | 4/5 | 18 paires, 2 CV EN, textes et sélection de langue ; 1 point : médias historiques et réserves linguistiques/visuelles. |
| Responsive | 3/7 | Contrats CSS et structure réussis ; 4 points non démontrés aux huit tailles, zoom et orientations. |
| Accessibilité | 4/8 | Structure, noms, évitement, contrastes déclarés, jeux et alternatives partielles ; 4 points : audit réel, PDF balisés et alternatives exhaustives manquants. |
| Performance | 3/5 | Mesures d'octets, WebP sans perte, chargement et pause testés ; 2 points : pas de LCP/CLS/INP, CPU ni Lighthouse. |
| SEO | 4/5 | Sitemap, hreflang, JSON-LD, métadonnées et 404 statiquement contrôlés ; 1 point : indexation et partage réels. |
| Sécurité et maintenabilité | 3/5 | Code simple, encodage, inventaire et migration de version Plotly ; 2 points : CDN, CSP, licences et autorisation encore à qualifier. |
| **Total** | **71/100** | Note prudente documentaire/locale ; non certifiée, ne masque aucun bloqueur de publication. |

## Comparaison équitable avec V5

AUDIT.md évalue la référence V4 lors de V5 : 37/57 sur huit domaines du barème initial, soit 64,9 % de ce sous-ensemble. Les 43 autres points étaient non notés, pas perdus. Ne pas comparer directement 64,9 à 71.

| Critère comparable du barème V5 | V5 initial | V16 appréciation sur même sous-ensemble |
|---|---:|---:|
| Positionnement | 6/8 | 7/8 |
| Hiérarchie | 4/8 | 6/8 |
| Expérience | 7/10 | 8/10 |
| Projets | 7/10 | 8/10 |
| Preuves | 6/10 | 8/10 |
| Rédaction | 4/6 | 5/6 |
| Code | 2/3 | 2/3 |
| Contact | 1/2 | 2/2 |
| Total | 37/57 | 46/57 (80,7 %) |

Progression indicative +9/57, sur périmètre commun uniquement. Le gain tient surtout aux cas, accès aux CV, parité linguistique et aux preuves locales. Aucune note de rendu inventée. L'objectif 90/100 du cahier n'est pas démontré.

## Simulations expertes (non chronométrées, aucune personne interrogée)

| Profil | 10 secondes | 30 secondes | 3 minutes | Risque ou obstacle |
|---|---|---|---|---|
| RH | Nom, titre, deux CV en accueil | Deux cas métier et deux projets C++ | Parcours, formation, CV, contact | Vérifier visibilité réelle au premier écran. |
| Responsable technique | Distinction pro/personnel | Cas RH : règles côté serveur, transactions | Architecture, limites, maintenance et méthode IA | Pas de source interne ni résultat d'exploitation public. |
| Senior C/C++ | Logo titre et GitHub | Télémétrie, pipeline binaire, réseau | Fiche avec lien dépôt, scénario CRC/FIFO, code WASM | Portage ne prouve pas réseau natif ou matériel. |
| Senior Full Stack | Cibles et CV Full Stack | Cas métier et responsabilités | Habilitations, architecture, coordination, orchestration | Pas de démo des applications RH (confidentialité). |
| International | Lien EN, titre et CV EN | Cas et projets traduits | Démo EN, CV, dépôt et contact | Navigation et longueur réelle en EN non observées. |

Le parcours se déduit des liens et de l'ordre du HTML, pas d'un oculomètre. Les deux CV de chaque langue sont directement accessibles de l'accueil. Les 4 PDF ont été rendus et examinés : une page chacun, aucune coupure manifeste dans les rendus ; la charte du CV C++ FR reste différente des autres. Taille typographique et balisage pour lecteur d'écran restent à améliorer. Le CV C++ met davantage en avant spatial/télécoms ; conserver son positionnement et l'adapter à chaque offre si nécessaire.

## V16.1 — actualisation uniquement sur preuves nouvelles

| Domaine | V16 | V16.1 | Évolution justifiée |
|---|---:|---:|---|
| Direction artistique | 9/15 | 11/15 | 36 premiers écrans FR/EN examinés en deux tailles, centrage corrigé ; pas de revue complète en profondeur ni navigateur récent |
| Qualité éditoriale | 8/10 | 8/10 | Pas de changement ni relecture indépendante |
| Positionnement | 9/10 | 9/10 | Confirmé visuellement, pas de preuve supplémentaire de C pur |
| Expérience | 8/10 | 8/10 | Autorisation et preuves publiques restent à établir |
| Projets | 8/10 | 8/10 | Rendus des fiches ; pas de qualification native |
| Laboratoire | 8/10 | 9/10 | 16 scénarios DOM après correction ; tactile, console moderne et CSP non qualifiés |
| Internationalisation | 4/5 | 4/5 | Parité visuelle initiale confirmée, historique et médias restent hors parité |
| Responsive | 3/7 | 5/7 | 288/288 contrôles à chaque étape ; paysage et zoom avant seulement ; tactile et audit récent manquent |
| Accessibilité | 4/8 | 5/8 | Contrastes calculés et restitution du focus sur échantillon réel ; audit WCAG/RGAA, PDF balisés et lecteur d'écran manquent |
| Performance | 3/5 | 3/5 | Pas de Lighthouse ou Web Vitals |
| SEO | 4/5 | 4/5 | Pas de publication/indexation/partage vérifiés |
| Sécurité/maintenabilité | 3/5 | 3/5 | CSP en échec sur ancien navigateur, Plotly et Leaflet non qualifiés, droits à confirmer |
| **Total** | **71/100** | **77/100** | Amélioration de preuve et correctifs étroits, pas une certification |

Simulation experte affinée : au premier écran à 390 et 1440, nom, titre C/C++/Full Stack, liens CV et portrait sont visibles (portrait partiel à 390). Les deux cas métier et projets sont identifiables depuis les pages et amorces visuelles. Les interactions de laboratoire confirment les chemins techniques pour une consultation prolongée, sans mesurer 10/30/180 secondes ni observer de recruteur. Le score reste sous l'objectif 90/100 du cahier ; les retraits antérieurs sans nouvelles preuves demeurent.


## V16.2 — note actualisée sur nouvelles preuves uniquement

| Domaine | V16.1 | V16.2 | Motif |
|---|---:|---:|---|
| Direction artistique | 11/15 | 11/15 | Pas de refonte et pas de nouvelle revue exhaustive en profondeur |
| Éditorial | 8/10 | 8/10 | Inchangé |
| Positionnement | 9/10 | 9/10 | Inchangé |
| Expérience | 8/10 | 8/10 | Autorisation et preuves publiques restent ouvertes |
| Projets | 8/10 | 8/10 | Pas de qualification native supplémentaire |
| Laboratoire | 9/10 | 9/10 | Scénarios Firefox confirmés ; pas de preuve native/matériel |
| Internationalisation | 4/5 | 4/5 | Hors parité historique et médias restent inchangés |
| Responsive | 5/7 | 6/7 | Firefox récent, scénarios tactiles émulés de confiance ; Chromium récent, zoom natif et matériel restent non qualifiés |
| Accessibilité | 5/8 | 6/8 | Clavier natif, arbre AX, axe et contraste réel corrigé ; contrôles manuels et PDF non balisés demeurent |
| Performance | 3/5 | 3/5 | Pas de Lighthouse |
| SEO | 4/5 | 4/5 | Pas d'indexation/partage effectif |
| Sécurité/maintenabilité | 3/5 | 4/5 | CSP opérationnelle sous Firefox, rendu Plotly réel, SRI Leaflet vérifiée et périmètre de publication démontré ; CDN/autorisation/CSP Chromium non acquis |
| **Total** | **77/100** | **80/100** | +3 sur preuves nouvelles ; objectif 90 non démontré |

Les autres retraits de V16 et V16.1 demeurent, notamment preuves C pur, natifs, profondeur de rendu, droits et contenus historiques. La note est une appréciation argumentée, non un taux de conformité. Pas de point pour les simples réexécutions de tests ni pour une métrique non mesurée.
