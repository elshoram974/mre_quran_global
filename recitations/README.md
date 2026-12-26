# Recitations served from here

The app streams and downloads recitations from their own hosts. A file is copied here only when the original
cannot be played correctly. Served at `https://elshoram974.github.io/mre_quran_global/recitations/<path>`.

| File | Recitation | Source | Why it is here |
|---|---|---|---|
| `mahmoud-husary/r5/039.mp3` (56,827,599 bytes, SHA-256 `92f4e52535ee7023d7a533d4eb31fec5188abb93c3e79933e24aaa1c4e4d417c`) | Surah Az-Zumar, Sheikh Mahmoud Khalil Al-Husary, Qalun from Nafi' | mp3quran.net, read 270: <https://cdn.mp3quran.net/audio/mahmoud-husary/r5/039.mp3> (32,173,721 bytes, SHA-256 `08f562facc5281148a931bb38488e459790c9a8e943344b3b5b9b974db75f691`, fetched 2026-12-22) | The source file changes its bit rate, so a player lands up to 6.8 s away from an ayah. This copy is at one bit rate (224 kbps) |
| `yasser-dosari/r1/004.mp3` (35,373,933 bytes, SHA-256 `71324d46e969ac2d7f0ecb10a8cc84817a649b1db0f99b9e072a2dd96a69390b`) | Surah An-Nisa, Sheikh Yasser Al-Dosari, Hafs from Asim | mp3quran.net: <https://cdn.mp3quran.net/audio/yasser-dosari/r1/004.mp3> (15,037,694 bytes, SHA-256 `1c7f63838cf665b7fcc8a2533c75de126b4c6cd4ae7838fbef6791c0f9592449`, fetched 2026-12-26) | The source file changes its bit rate, so a player lands up to 26 s away from an ayah. This copy is encoded again with ffmpeg (libmp3lame) at one bit rate (64 kbps) |
| `maher-muaiqly/r1/076.mp3` (4,809,919 bytes, SHA-256 `bb2ee59e27c8fcb3b199aeeed839ff86f948135d8676be9f2a9e9fef7df83d2f`) | Surah Al-Insan, Sheikh Maher Al-Muaiqly, Hafs from Asim | mp3quran.net: <https://cdn.mp3quran.net/audio/maher-muaiqly/r1/076.mp3> (7,202,996 bytes, SHA-256 `732ddbb61d7bb9c660f27141a698e9486b7fb6d84353cf0afe98e708776e83c2`, fetched 2026-12-26) | The source file changes its bit rate, so a player lands minutes away from an ayah. This copy is encoded again with ffmpeg (libmp3lame) at one bit rate (128 kbps) |
| `muhammad-minshawi/r2/042.mp3` (38,187,721 bytes, SHA-256 `ac3e22adeb96ab449a5ec31c34d2496b57baf8ca09f1601d04ce2664e88f746a`) | Surah Ash-Shura, Sheikh Muhammad Al-Minshawi (mujawwad), Hafs from Asim | mp3quran.net: <https://cdn.mp3quran.net/audio/muhammad-minshawi/r2/042.mp3> (49,028,224 bytes, SHA-256 `e4e08253dd1e945e1fc8f0a5a183618e4d7b43f44d1f24e71296ff9412ed39b6`, fetched 2026-12-26) | The source file changes its bit rate, so a player lands up to 12 s away from an ayah. This copy is encoded again with ffmpeg (libmp3lame) at one bit rate (128 kbps) |
| `muhammad-minshawi/r3/003.mp3` (75,005,283 bytes, SHA-256 `baddbddc69ef6f9925a25121442d60378a4b7d4691cee6add23dd5291015aadf`) | Surah Al-Imran, Sheikh Muhammad Al-Minshawi with children, Hafs from Asim | mp3quran.net: <https://cdn.mp3quran.net/audio/muhammad-minshawi/r3/003.mp3> (133,119,091 bytes, fetched 2026-12-26) and, for ayahs 75 to 92, EveryAyah's `Minshawy_Teacher_128kbps/003075.mp3` to `003092.mp3` | The source file has no ayahs 75 to 92: it is silent from 2974.1 s to 2977.1 s where they belong. This copy has them put in at 2974.6 s (made 6.5 dB louder to match the rest) and is encoded again with ffmpeg (libmp3lame) at one bit rate (64 kbps, mono) |

**The sound of `mahmoud-husary/r5/039.mp3` is not changed:** every frame's sound data is copied bit for bit (the app's
`tool/audio/repack_mp3_cbr.py`), and both files decode to the same samples
(`ffmpeg -i <file> -f s16le - | shasum -a 256` gives `3d1c648641906a8165386f7ba8b483035bac042253d60ca5a7cd0c3d69a761d0`
for each). The ID3 tag of the source, with its credit, is kept.

**Credit and licence:** the recitation is mp3quran.net's file, credited to the reciter and to mp3quran.net in the
app's licences page. mp3quran.net publishes no licence. The letter asking for written permission is drafted in the
app's `docs/PERMISSION_LETTERS_TO_SEND.md` (item 8), to be sent by the app's owner. To withdraw the copy, delete it and
release the app without it.

## Repaired ayah files (`repairs/`)

EveryAyah's file for these ayahs is empty, holds another ayah's words, or begins mid-shift, so the app asks here
(D-230 in the app's `docs/DECISIONS.md`). Fetched and made 2026-12-24.

- **Cut from the same reader's surah recording on mp3quran.net, without re-encoding** (the neighbouring ayah files
  were found inside it to set the two ends): Ahmed Al-Ajamy (`https://cdn.mp3quran.net/audio/legacy/server10.mp3quran.net/ajm/128/`)
  `029029`, `033050`, `034029`, `037020`, `074040`; Al-Minshawi with children
  (`https://cdn.mp3quran.net/audio/muhammad-minshawi/r3/`) `002286`, `039006`, `056079`, `089030`; Fares Abbad
  (`https://cdn.mp3quran.net/audio/fares-abbad/r1/`) `007007`; Yassin Al-Jazaery, Warsh
  (`https://cdn.mp3quran.net/audio/yassen-jazairi/r1/`) `004012`, `004013`, `009008`, `012101`–`012111`, `017025`, `019030`, `019031`, `019091`, `021038`, `021057`,
  `026052`, `026106`, `026126`, `027038`, `028085`, `055062`, `055063`, `055075`, `056068`.
- **Copied unchanged from the EveryAyah file that holds the words** (`https://everyayah.com/data/<folder>/`):
  Al-Minshawi with children `056080`–`056086` (from `056079`–`056085`) and `089029` (from `089030`); Al-Jazaery
  `004014` (from `004012`), `027036` (from `027037`) and `027037` (from `027038`).
- **Az-Zukhruf 26 and 27 of Al-Minshawi with children** (made 2026-12-25): EveryAyah's `043026` holds 43:25 and its
  `043027` holds 43:26, so `043026` is a copy of `043027` and `043027` is cut from the surah recording (588.376 to
  599.540 s), without re-encoding.
- **The EveryAyah file with its start cut off, without re-encoding:** Al-Jazaery `012094` (it opened with the last
  word of 12:93).

**Credit and licence:** the recitations are EveryAyah's and mp3quran.net's files, credited in the app's licences
page. Neither publishes a licence; the letters asking for written permission are in the app's
`docs/PERMISSION_LETTERS_TO_SEND.md`. To withdraw a copy, delete it and release the app without its entry in
`repaired_clips.dart`.

| File | Bytes | SHA-256 |
|---|---|---|
| `repairs/Fares_Abbad_64kbps/007007.mp3` | 184,468 | `7653b1704fdfbd2c7fda5118ae52aa706fd1faa60661f391818461f2ca247173` |
| `repairs/Minshawy_Teacher_128kbps/002286.mp3` | 2,001,650 | `e5d9de547e62072d00f6394d33e0bef0348d479bc47f92ff33560fc34e28465e` |
| `repairs/Minshawy_Teacher_128kbps/039006.mp3` | 339,713 | `ebef51487973b354702a902f381e059ffd5a8cfa66add3cc73862c2db94394b7` |
| `repairs/Minshawy_Teacher_128kbps/043026.mp3` | 383,825 | `5d898f74ebf45b82fe62edb6729fbb5186d19ae91ce4eb73da48f8c5b78462b9` |
| `repairs/Minshawy_Teacher_128kbps/043027.mp3` | 180,087 | `f4df57a3811c82e6e007d0e2b21f14c4a6f026b5dae9501dc158ce44915ddcf3` |
| `repairs/Minshawy_Teacher_128kbps/056079.mp3` | 432,473 | `f4bb7c4bc689e07e6b82bca93b43e427fd66baed84841974f7b2562cc0d4a6ca` |
| `repairs/Minshawy_Teacher_128kbps/056080.mp3` | 187,802 | `d4c21cd4005aa4c7995eb04e27f15eec06876665afc4fb086d832ee985e68696` |
| `repairs/Minshawy_Teacher_128kbps/056081.mp3` | 207,028 | `b3d6da5eb60b05aa43089d145426141feaa89db7177d63a6201be8c44d2e5d9e` |
| `repairs/Minshawy_Teacher_128kbps/056082.mp3` | 217,059 | `6b8231a3b58e96dfa7bdd417e15d77d85f5bff5f30ce72b03bffd8baae01987f` |
| `repairs/Minshawy_Teacher_128kbps/056083.mp3` | 196,997 | `3ba3e96116e947d1a27afcff9d2dd5f4427d368c24b207a6a2dbbff3b52d4fa5` |
| `repairs/Minshawy_Teacher_128kbps/056084.mp3` | 203,267 | `e940eb776eb2991953bfad8feb093e4b35a6e7b1b05260502646ea6c9c7de59c` |
| `repairs/Minshawy_Teacher_128kbps/056085.mp3` | 254,676 | `2282a41e99c524d9208773263f82cb4fda702b585b242cbce4c5c7af606c1494` |
| `repairs/Minshawy_Teacher_128kbps/056086.mp3` | 250,078 | `f72fa3fbf310482b599eb5f32eafd5f3d17d380a5383dc5c3359c506346b1e67` |
| `repairs/Minshawy_Teacher_128kbps/089029.mp3` | 116,749 | `cc86c8416befde659326e6a981280ba20dcc3bb3b3a543b09be7e69a09e7233c` |
| `repairs/Minshawy_Teacher_128kbps/089030.mp3` | 130,029 | `1e93e3ea339c6bbf66c65ab86542351d024cb191e048bfa28440081fb7df8a39` |
| `repairs/ahmed_ibn_ali_al_ajamy_128kbps/029029.mp3` | 609,741 | `f56afbb2d8d86a6dd27e37dc2cf267219d5e8744191c8b4bcead0f5ffcf6a784` |
| `repairs/ahmed_ibn_ali_al_ajamy_128kbps/033050.mp3` | 1,449,317 | `2fe0cdfec841f8314ec8337fed21c365e35d067da830ab55a54b2aabbcf69960` |
| `repairs/ahmed_ibn_ali_al_ajamy_128kbps/034029.mp3` | 174,542 | `55b4c62e9981bbd3b67dc88e0dc00763b4e06f7aa01fc30951ef63e18a780e34` |
| `repairs/ahmed_ibn_ali_al_ajamy_128kbps/037020.mp3` | 117,072 | `5d97d01229691ff9c5a4d60e0be8b881029caa53bebe4beef2270663454e285a` |
| `repairs/ahmed_ibn_ali_al_ajamy_128kbps/074040.mp3` | 256,044 | `abeb115f75ede6c11df7ecf568ff5ee63dee28cd39a4dda4808fbcd8944a00b0` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/004012.mp3` | 1,287,836 | `0f0c07bf2feabd1efe008f0f13079265e6465f2af329573c4720b91049c8207f` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/004013.mp3` | 238,940 | `5f42ac520e3ca6ba1e2ce80d5c840817f671f4f050cbdbb00cf221f6862f7dc3` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/004014.mp3` | 129,914 | `c236af63887419d2d9dc95ee5d23a5c620a489710fa383684cf8fae1a89e6a51` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/009008.mp3` | 256,462 | `fa616e6b600f83ed0d7ba7d6e6c3c878e50db3100dd1212ec587a6ce7994a0c6` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012094.mp3` | 60,726 | `93c2cdaab04f39a20eafdf5243148390c86bc94478ffafcbdea4c0600e879fea` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012101.mp3` | 273,075 | `45bc0afd1245b6604606bda18bd5222125fb08f57da423d10c3735c45f4a2ab4` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012102.mp3` | 258,655 | `bb3a615f485f1a55316466f69aa302aeb2267b17d3df6f06c3e0a7fa03f6370d` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012103.mp3` | 113,206 | `9eb3b290b4e2aebfda807c4fdcfc6fbbcd6d47eca327eb013374650b715623a0` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012104.mp3` | 100,668 | `4dc6ee9be03f83bc9de0fcdf09f24d0cc522cc70b69bf333b1d47d7f12189922` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012105.mp3` | 133,895 | `f3331463d2cfa234987a5b733f187bc235c72d8e7606028267f170ae8bef19ee` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012106.mp3` | 95,338 | `b30487094bc38627dca9e6a0578288b0a9e7be121a59b39930d3c8e3c4989c89` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012107.mp3` | 211,009 | `5286fc4daa5615008ec25b8da0bd62c767e9f9e4e04d5c24c2e92606d9c6ea87` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012108.mp3` | 241,729 | `08e83f413c1e7d6f326ec4a484a3c3e4cd5115ee17bf9875276fdfbaae4224b0` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012109.mp3` | 380,596 | `12dccb1dba790765334503e9aec702332200b72857a741f7562056230a1cdafd` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012110.mp3` | 468,994 | `528520b9139711a4aa98ac343d07e14e50de65c19ac0ca2a8457230f19c82959` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/012111.mp3` | 399,090 | `0692071562d13b98f3c37fa7e1f7326c6d84851cac98a4b25238daad2c31f1ae` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/017025.mp3` | 209,754 | `1742a73a3d34bbe7536fc89fc88a6eae7efff623f27f1a661ac8ea52169e3d9e` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/019030.mp3` | 134,522 | `6b27cfe21634ee03669e3f7ad1dd8023bd5fa706978d91010869ba77619bab89` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/019031.mp3` | 152,390 | `02e08ac54491b4f1f0400d525c213cdc75e64abf3328fb91184c23714cb055ea` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/019091.mp3` | 57,408 | `bd56ff11e27948177c0e47d123ab46b40b380a91014776d4fae87f84f3e1365c` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/021038.mp3` | 101,294 | `ff47d097d8ac9463b2d63f060fa04bc4341118acbd6920de2857fbeedcc7c6f1` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/021057.mp3` | 118,222 | `2f6ed649d4ba930cdc839f20c7f7c88d3072a4c8beffb4ba56f7e0788ded653c` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/026052.mp3` | 354,264 | `081e369c507d1563ae6a978bdaa8bb9f8758216ad5accd18013643ac8ef7bf5a` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/026106.mp3` | 213,203 | `62f90d7f19c8f39b26262b254cba6807b550d099f66ab33bed3aafbdff7d286f` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/026126.mp3` | 104,115 | `7ac8ed95998e53b3f4cd0a1649428a34b42c46bb4f1136b031f2910571c65d68` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/027036.mp3` | 113,913 | `e984fcec3285462228b9a411c72fd5d0780440d5648add745c7f9b457a8fcc15` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/027037.mp3` | 77,446 | `cb94808c642af4edf97a25e00de7bc74309053cb53ad9b88fd5cd704bd20664a` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/027038.mp3` | 162,735 | `43662f2857b98e503a12d290fa7ce78d94a8e33b94fc9370f3f340e73084d1d3` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/028085.mp3` | 385,401 | `cb82b1d006d6be9adcd3c8832794b1eefc7b6540f055ca7737df4ffef7938b7c` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/055062.mp3` | 43,303 | `ed62d2e4ee9a0066ed351983d89b45c4ce9e24bc8a75453308b2c9bd4c32ac8a` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/055063.mp3` | 112,893 | `4cfe2a40c726f3bd61151c7e385eaf32a8447f5cf37ad27ef0d58ec4ea674f4b` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/055075.mp3` | 105,056 | `c326cca9299c3c804720f3edafb55b8bd5ed1b2dbb0c5674a3c9e299b07361dc` |
| `repairs/warsh/warsh_yassin_al_jazaery_64kbps/056068.mp3` | 102,548 | `d40809a93afa93ac962f31ed580847eed35e745c685d3fb3eca7682023dd86b9` |
