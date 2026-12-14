# Lokale Validierung vom 14.12.2026

- Vollständiger Merge: 166 approved Rezepte aus 40 Qualitätschargen.
- Rezeptstruktur ohne Fehler; 14 bestehende Warnungen in älteren Rezepten, keine neue Warnung beim Pudding.
- REQUIRE_COMPLETE_RECIPE_QUALITY=1 ohne fehlende Detailfelder.
- 81 echte lokale Fotos: Manifest, Credits, Katalog und Lazy-Details konsistent.
- REQUIRE_ALL_IMAGE_REFERENCES=1: alle 12 Bildprofile vollständig.
- Empfehlungstests für Mahlzeiten, Ernährungsprofile, Allergene, Zeitlimit, Proteinpriorität, Mengen und eindeutige IDs bestanden.
- Nährwertreproduktion mit tools/calculate-schokoladenpudding-20261214.py bestanden.
- node --check reserve-core-v3.js und git diff --check bestanden.
- Bildoriginal-SHA1 identisch mit Commons; lokale WebP-Datei 33334 Bytes / 700 × 481 Pixel.
- waitMinutes=240 berücksichtigt die vier Stunden Kühlzeit im bestehenden Zeitfilter. Einzige UI-Änderung ist «Std. Einweichen» zu «Std. Wartezeit».

Upload ausschliesslich neuer Batch, Fotomanifest, Fotodatei, reserve-core-v3.js, Nährwertrechner und Belege dieses Ordners. Generierte Rezeptkataloge, Details und Anreicherungen älterer Batches ausgeschlossen.

Die Browser-Prüfung der bestehenden Wartezeit erwartete noch die bewusst geänderte Anzeige «Einweichen». Erwartung auf «Wartezeit» aktualisiert und derselbe Browsertest prüft nun zusätzlich den neu geladenen Pudding mit vier Stunden Wartezeit/Kühlhinweis und unverändertem waitMinutes=240. Veröffentlichung erst nach bestandenem neuem CI-Lauf.
