# Lokale Prüfungen, 11.12.2026

- Vollständiger Merge: 165 approved Rezepte aus 39 Qualitätschargen.
- Strukturprüfung ohne Fehler; 14 bestehende Warnungen ausschliesslich in älteren Rezepten, keine im neuen Waffelrezept.
- REQUIRE_COMPLETE_RECIPE_QUALITY=1: keine fehlenden Detailfelder.
- 78 geprüfte lokale Fotos: Manifest, Bildnachweise, Katalog und Lazy-Details stimmen überein.
- REQUIRE_ALL_IMAGE_REFERENCES=1: 12 Bildprofile vollständig.
- Empfehlungstests bestanden (Mahlzeiten, Ernährung, Allergene, Zeitlimit, Proteinpriorität, Mengen, eindeutige IDs).
- Nährwertreproduktion: python tools/calculate-waffeln-20261211.py erfolgreich.
- git diff --check erfolgreich.

Nur explizit aufgelistete Quelldateien für diesen Import übertragen; generierte Kataloge und Änderungen der lokalen Anreicherung an älteren Batches sind Build-Artefakte und nicht Bestandteil des PR.
