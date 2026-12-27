# Mushafi: global files

Every media file the Mushafi app downloads, and its privacy policy, served with GitHub Pages from the
branch `global` of `elshoram974/mre_quran_global` (`AppConfig.mediaBase` in the app). New media goes here:

| Folder | What | Served at |
|---|---|---|
| `adhan/` | Adhan recordings, and the dua after the adhan in Sheikh Mishary Alafasy's voice, downloaded on demand, cleaned by the app's `tool/audio/build_adhan_audio.py` (Sheikh Al-Shaarawy's dua ships inside the app now; its file stays here for earlier versions of the app, which download it) | `https://elshoram974.github.io/mre_quran_global/adhan/<id>.m4a` |
| `recitations/` | A surah file of a recitation whose original cannot be sought correctly; sources and checksums in `recitations/README.md` | `https://elshoram974.github.io/mre_quran_global/recitations/<path>` |
| `tafsir/` | Classical tafsirs from Quranpedia.net, a surah at a time, downloaded on demand; sources and versions in `tafsir/README.md` | `https://elshoram974.github.io/mre_quran_global/tafsir/<book>/<surah>.json.gz` |
| `backgrounds/` | Portrait nature loops laid behind an ayah when it is shared as a video, by section, downloaded on demand; sources, licence and checksums in `backgrounds/README.md` | `https://elshoram974.github.io/mre_quran_global/backgrounds/<section>/<id>.mp4` |
| `sounds/` | The original nature recordings the app's own sound loops are made from; not downloaded by the app; sources in `sounds/README.md` | |
| `privacy/` | The privacy policy (Arabic and English) | `https://elshoram974.github.io/mre_quran_global/privacy/` |
| `LINKS.md` | Every address the app downloads from | |

## Publishing

Commit and push the branch `global`; GitHub Pages (Settings, Pages: branch `global`, folder `/ (root)`)
publishes it within a minute or two.

## Changing a file

The app checks every download against its SHA-256 in `assets/adhan/voices.json`. A changed file needs the
app's catalogue rebuilt (`python3 tool/audio/build_adhan_audio.py ...`) and a new release of the app;
until then the app falls back to the original recording.
