# Lokale Validierung am 13.12.2026

- Vollständiger Merge: 165 approved Rezepte aus 39 Qualitätschargen, keine doppelte neue Rezeptkopie.
- Rezeptstrukturprüfung ohne Fehler, 14 bestehende Warnungen unverändert.
- Vollständigkeitsaudit REQUIRE_COMPLETE_RECIPE_QUALITY=1 ohne fehlende Detailfelder.
- Fotoprüfung: 80 lokale Fotografien; Manifest, Bildnachweise, Katalog und Lazy-Details stimmen überein.
- Bildreferenzen REQUIRE_ALL_IMAGE_REFERENCES=1: alle 12 Bildprofile vollständig.
- Empfehlungstests für Ernährungsprofile, Mahlzeiten, Allergene, Zeitlimit, Proteinpriorität, Mengen und eindeutige IDs bestanden.
- Finale WebP-Datei visuell geprüft: ganze Schale/Speise erhalten, ausschliesslich Tuchränder beschnitten; 700 × 700 Pixel, 80890 Bytes.
- git diff --check erfolgreich.

Nur Fotomanifest, neues WebP und Quellenbelege dieses Ordners übertragen. Generierte Kataloge/Details sowie lokale Anreicherungen älterer Batches sind nicht Bestandteil des PR.
