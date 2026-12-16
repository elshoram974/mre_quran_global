# Tafsir books

The classical tafsirs the Mushafi app downloads, one file a surah (`<book>/<surah>.json.gz`).

**Source: [Quranpedia.net](https://quranpedia.net) (الموسوعة القرآنية)**, under its
[data licence](https://quranpedia.net/dumps/LICENSE.md) (version 2026-12-12), which asks anyone republishing the data
to credit Quranpedia.net with a link and to state the version of each dump:

| Folder | Book | Edition | Dump |
|---|---|---|---|
| `tabari/` | جامع البيان في تأويل آي القرآن، أبو جعفر محمد بن جرير الطبري (ت 310هـ) | تحقيق أحمد شاكر، مؤسسة الرسالة، الطبعة الأولى 1420هـ - 2000م | [tafsir-book-4](https://quranpedia.net/dumps/tafsir-book-4.json.gz), version 2026-08-10 |
| `ibn_kathir/` | تفسير القرآن العظيم، أبو الفداء إسماعيل بن عمر بن كثير (ت 774هـ) | تحقيق سامي سلامة، دار طيبة، الطبعة الثانية 1420هـ | [tafsir-book-136](https://quranpedia.net/dumps/tafsir-book-136.json.gz), version 2026-08-10 |
| `baghawi/` | معالم التنزيل، أبو محمد الحسين بن مسعود البغوي (ت 516هـ) | تحقيق محمد عبد الله النمر وآخرين، دار طيبة، الطبعة الرابعة 1417هـ | [tafsir-book-2](https://quranpedia.net/dumps/tafsir-book-2.json.gz), version 2026-08-10 |
| `qurtubi/` | الجامع لأحكام القرآن، أبو عبد الله محمد بن أحمد القرطبي (ت 671هـ) | تحقيق أحمد البردوني وإبراهيم أطفيش، دار الكتب المصرية، الطبعة الثانية 1384هـ | [tafsir-book-366](https://quranpedia.net/dumps/tafsir-book-366.json.gz), version 2026-11-28 |
| `jalalayn/` | تفسير الجلالين، جلال الدين المحلي (ت 864هـ) وجلال الدين السيوطي (ت 911هـ) | دار الحديث، القاهرة، الطبعة الأولى 1422هـ - 2001م | [tafsir-book-272](https://quranpedia.net/dumps/tafsir-book-272.json.gz), version 2026-08-10 |

The words are the source's. Taken out: markup, the editors' introductions and footnotes, and stray manuscript folio
marks. Each file is `{"texts": [...], "ayahs": [...]}`: every passage once, and for each ayah its passage's place in
`texts` (-1 when the book has none).

Built by the app's `tool/build_tafsir_books.py`; do not edit by hand. The app checks every file against its SHA-256
in `assets/quran/tafsir/books.json`, so a changed file needs a new release of the app.
