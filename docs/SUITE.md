# Feuille de route
V5 : audit statique et benchmark textuel livrés, qualification visuelle ouverte.
V6 : identité éditoriale CSS livrée, tests moteurs réussis ; validation visuelle et benchmark graphique restent ouverts. Pages historiques et interfaces spécifiques des laboratoires préservées.

Prochain incrément V7 : page d'accueil. Réduire les répétitions, sélectionner 3 ou 4 réalisations, rendre immédiatement accessibles CV, projets et contact. Conserver les contenus détaillés dans les pages secondaires et les démonstrations. Examiner le rendu si possible.

Puis V8 expérience professionnelle ; V9 projets personnels ; V10 laboratoire ; V11 rédaction/CV/contact ; V12 anglais ; V13 responsive ; V14 accessibilité ; V15 performance/SEO/sécurité ; V16 qualification finale. À chaque étape : tests, ZIP intégral et prochain prompt.

V7 livrée : accueil raccourci, quatre réalisations, ancres conservées. Qualification visuelle ouverte.
Prochain incrément V8 : études de cas professionnelles anonymisées, responsabilités réelles, architecture, contraintes, sécurité, tests et maintenance. Aucun code ni donnée interne. Puis V9 à V16 selon la feuille de route ci-dessus.

V8 livrée : études de cas anonymisées, schémas de principe, tests de non-régression réussis ; rendu et autorisation de publication à confirmer.
Prochain incrément V9 : présentation des huit projets personnels, preuves publiques, compositions adaptées, limites et liens ; conserver accueil, études professionnelles et démonstrations. Puis V10 à V16 selon la feuille de route.

V9 livrée : catalogue et huit études de cas, diagrammes conceptuels, tests WASM réussis. Rendu, vérification des dépôts natifs et capture GTK restent ouverts.
Prochain incrément V10 : laboratoire interactif ; vérifier chargement, erreurs, commandes, clavier, mobile, distinction WASM/maquette, liens et tests. Préserver les pages éditoriales. Puis V11 à V16 selon la feuille de route.


## V10
V10 livrée partiellement : guides et repli, identité commune, commandes clavier supplémentaires, moteurs recompilés et testés. Prochain incrément V11 : rédaction, recrutement, CV, liens et parcours recruteur. V12 à V16 inchangées.

## V11
CV Full Stack ajouté, CV C++ conservé, accès aux deux CV depuis accueil, parcours et contact. Corrections rédactionnelles ciblées ; relecture historique exhaustive ouverte. V12 : internationalisation FR/EN, traduction fidèle, sélecteur de langue, métadonnées et navigation cohérentes, préserver les URLs françaises et les démonstrations. V13–V16 inchangées.

## V12
Livraison partielle : 14 synthèses EN. Avant qualification finale, compléter traductions détaillées, messages JS, CV anglais et tests de navigation. V13 : responsive aux largeurs 320 à 1920 px, navigation, images, démonstrations, zoom et débordements ; conserver les URLs et moteurs. V14–V16 inchangées.

## V12 FINAL — reprise dans l'ordre initial

Livraison des 17 paires principales, 8 démos traduites (smoke tests JS/WASM dans Node), 2 CV EN, liens locaux et parité structurelle. Qualification navigateur bloquée : prévoir le contrôle des deux langues à la prochaine étape. Les archives FR, médias originaux, liens externes, autorisation professionnelle restent des réserves explicites. Aucune validation complète RGAA, responsive ou performance acquise.

1. **V13 — Responsive design** à partir de `Portfolio_Guillaume_Lemonnier_V12_FINAL.zip`. Vérifier navigation, sélecteur FR/EN, compositions, images, schémas, commandes de lab, orientations, zoom et débordements aux 8 résolutions prévues. Captures lorsque navigateur disponible ; tests avant/après. ZIP intégral V13.
2. **V14 — Accessibilité** à partir de V13 effective : WCAG 2.2 AA / RGAA, sémantique, clavier, focus, contrastes, Canvas/alternatives, messages, PDFs. Aucun résultat anticipé. ZIP intégral V14.
3. **V15 — Performance, SEO et sécurité** à partir de V14 effective : mesures, optimisation, métadonnées, confidentialité, sécurité défensive et GitHub Pages. ZIP intégral V15.
4. **V16 — Qualification finale** seulement après livraison et qualification documentée des trois incréments ; reprendre la matrice du cahier des charges, les échecs et limites restantes.

V13–V15 ont été reportées et ne sont pas réalisées dans V12 FINAL. Ne pas les marquer validées. Ne pas passer à l'étape suivante sans ZIP effectif et qualification documentée.

## V13 — livraison effective, qualification partielle

V13 réalisée sur V12 FINAL, modifications responsive statiques et tests de non-régression livrés dans le ZIP intégral. Qualification navigateur avant/après bloquée (Chromium inexécutable). Les huit largeurs, zooms réels, portrait/paysage, tactile réel, rendu des deux langues et navigation clavier doivent être contrôlés sur une machine disposant d'un navigateur. Le test optionnel `tests/verify-responsive.py` et le rapport `docs/RESPONSIVE.md` permettent de reprendre cette qualification. Aucun critère visuel n'est considéré validé faute de preuve.

**Prochain incrément : V14 — Accessibilité WCAG 2.2 AA / RGAA**, exclusivement à partir de `Portfolio_Guillaume_Lemonnier_V13.zip`. Préserver la V13, ses corrections et ses réserves ; traiter sémantique FR/EN, focus et clavier, contrastes, messages dynamiques, alternatives SVG/Canvas, animations, PDF, tests outillés lorsque disponibles. Contrôler le responsive hérité si le navigateur devient disponible ; documenter toute correction démontrée. Livrer ZIP intégral V14 et qualification. Ensuite V15 performance/SEO/sécurité, puis V16 qualification finale intégrale, sans considérer les travaux reportés ou contrôles non exécutés comme acquis.

## V13.1 — complément éditorial
À la demande de l'auteur, ajout de la page bilingue consacrée à l'orchestration du développement avec des agents IA. Le site compte 18 paires principales. Les 17 paires d'origine restent conservées. Les tests statiques et Node réussissent ; qualification visuelle toujours ouverte.

**Source désormais retenue pour V14 : `Portfolio_Guillaume_Lemonnier_V13_1.zip`** (V13.1 cumulative). V14 : accessibilité WCAG 2.2 AA / RGAA, en conservant la page orchestration, les 18 paires, CV, moteurs et réserves précédentes. Reprendre les contrôles responsive réels quand le navigateur le permet. Ensuite V15, puis V16. 

## V14 — livraison effective, qualification partielle
Accessibilité des 18 paires traitée dans une série de corrections ciblées, tests statiques et Node/WASM réussis. Voir ACCESSIBILITE.md. Aucun taux de conformité RGAA/WCAG ni validation visuelle complète. Les PDF sont non balisés, les alternatives des jeux graphiques restent partielles, et les vérifications navigateur V13/V14 restent bloquées. Conserver ces réserves pour V15 et V16.

**Prochain incrément : V15 — Performance, SEO et sécurité**, source exclusive Portfolio_Guillaume_Lemonnier_V14.zip. Audit des ressources et référence mesurée, optimisation préservant les vrais visuels et moteurs, SEO FR/EN, canoniques/hreflang, sitemap/robots/404/partage, sécurité défensive et confidentialité, compatibilité GitHub Pages et tests. Ne pas déployer. Reprendre les contrôles responsive/accessibilité navigateur si possible, les documenter sans les déclarer acquis. Puis qualifier V16 selon tout le cahier des charges, avec réserves explicites.

## V15 — livraison effective, qualification partielle
Optimisations de ressources et boucles, SEO bilingue et sécurité défensive livrés sur V14. Tests locaux réussis ; qualification navigateur encore bloquée. Aucun déploiement. Voir PERFORMANCE.md, SEO.md, SECURITE.md. Ne pas assimiler les six suites à une validation complète du cahier des charges.

**Prochain incrément : V16 — qualification finale exhaustive**, source exclusive `Portfolio_Guillaume_Lemonnier_V15.zip`. Reprendre chaque exigence du cahier des charges, établir une matrice avec preuve et statut, exécuter les suites et la qualification navigateur réelle si possible, corriger les anomalies justifiées sans régression. Priorités : risque Plotly historique (mise à niveau et tests), confidentialité et licences, CSP compatible WASM, 18 paires, quatre CV principaux et anciens PDF, huit ateliers FR/EN, responsive et accessibilité réels, performance et SEO. Si un contrôle reste bloqué, consigner le motif et les étapes reproductibles ; aucune conformité ni note maximale sans justification. Livrer ZIP intégral V16 et conclusion de publication explicite (apte, sous réserves ou non qualifié), sans déployer automatiquement.

## V16 — livraison et suite corrective
La campagne finale est documentée, mais pas entièrement qualifiée. Source prochaine : Portfolio_Guillaume_Lemonnier_V16.zip. La V16.1 doit fermer les portes de PUBLICATION.md : en priorité rendu/recette navigateur 36 pages et huit démos FR/EN, autorisation et confidentialité, CDN Plotly et Leaflet, CSP réelle, RGAA/WCAG, PDF, mesures Lighthouse, liens et licences. Compléter benchmark visuel. Ne pas modifier l'identité graphique ou les moteurs sans défaut démontré ; ne pas déployer sans accord. Réexécuter les dix suites, mettre à jour la matrice et la conclusion. ZIP intégral V16.1 si corrections nécessaires.

## V16.1 — livraison corrective
Source suivante : Portfolio_Guillaume_Lemonnier_V16_1.zip. Note 77/100, NON QUALIFIÉ au sens strict. Chromium Qt ancien a permis les 36 pages × 8 tailles avant/après, captures et 16 scénarios FR/EN. Trois fichiers de production corrigés sans toucher aux moteurs et CV. Aucune CSP activée. V16.2 doit traiter uniquement les portes restantes de PUBLICATION.md : navigateur récent, tactile et accessibilité réelle, autorisation auteur et licences, CDN/Plotly/Leaflet, CSP moderne, Lighthouse et externes. Préférer un environnement réellement équipé ; ne pas répéter les mêmes tests pour augmenter artificiellement la note. Livrer ZIP intégral et nouvelle matrice, sans déployer.


## V16.2 — livraison et réserves finales
Source cumulative : Portfolio_Guillaume_Lemonnier_V16_2.zip. 80/100, NON QUALIFIÉ au sens strict. Ne pas relancer à l'identique les campagnes précédentes. Avant un GO, disposer de Chromium récent et Lighthouse, d'un lecteur d'écran et d'une recette manuelle complète, de mobiles réels et de sources PDF pour balisage ; vérifier en ligne le CDN Plotly et liens restants, licences et provenance ; obtenir l'accord propriétaire pour publication des études, CV, archives et médias. Reprendre uniquement les anomalies/contrôles non validés. Candidat CSP testé sous Firefox mais non activé ; ne pas élargir arbitrairement la politique. Manifest candidat local disponible, pas de déploiement. Aucun travail de refonte nécessaire pour cet incrément.
