# Частотный список грузинского

`kat_wikipedia_2021_100K-words.txt` — словник из Leipzig Corpora Collection, корпус `kat_wikipedia_2021_100K` (грузинская Википедия, 2021). Лицензия CC BY (https://wortschatz.uni-leipzig.de/en/usage). Скачан 2026-12-12 с https://downloads.wortschatz-leipzig.de/corpora/kat_wikipedia_2021_100K.tar.gz.

Формат: номер в списке (по убыванию частоты) ⇥ слово ⇥ число вхождений. Для нужд книги из него берутся первые полноценные слова на каждую букву (см. `build/ch0.py`, `decisions.md`).
