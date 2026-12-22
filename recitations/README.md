# Recitations served from here

The app streams and downloads recitations from their own hosts. A file is copied here only when the original
cannot be played correctly. Served at `https://elshoram974.github.io/mre_quran_global/recitations/<path>`.

| File | Recitation | Source | Why it is here |
|---|---|---|---|
| `mahmoud-husary/r5/039.mp3` (56,827,599 bytes, SHA-256 `92f4e52535ee7023d7a533d4eb31fec5188abb93c3e79933e24aaa1c4e4d417c`) | Surah Az-Zumar, Sheikh Mahmoud Khalil Al-Husary, Qalun from Nafi' | mp3quran.net, read 270: <https://cdn.mp3quran.net/audio/mahmoud-husary/r5/039.mp3> (32,173,721 bytes, SHA-256 `08f562facc5281148a931bb38488e459790c9a8e943344b3b5b9b974db75f691`, fetched 2026-12-22) | The source file changes its bit rate, so a player lands up to 6.8 s away from an ayah. This copy is at one bit rate (224 kbps) |

**The sound is not changed:** every frame's sound data is copied bit for bit (the app's
`tool/audio/repack_mp3_cbr.py`), and both files decode to the same samples
(`ffmpeg -i <file> -f s16le - | shasum -a 256` gives `3d1c648641906a8165386f7ba8b483035bac042253d60ca5a7cd0c3d69a761d0`
for each). The ID3 tag of the source, with its credit, is kept.

**Credit and licence:** the recitation is mp3quran.net's file, credited to the reciter and to mp3quran.net in the
app's licences page. mp3quran.net publishes no licence. The letter asking for written permission is drafted in the
app's `docs/PERMISSION_LETTERS_TO_SEND.md` (item 8), to be sent by the app's owner. To withdraw the copy, delete it and
release the app without it.
