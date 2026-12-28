# Khmer reden

Web-App, um Khmer sprechen zu üben, von Schweizerdeutsch oder Hochdeutsch aus. Ohne Khmer-Schrift, mit Audio und Lautschrift.

- `index.html`: die App
- `words.txt`: Wortschatz (`Hochdeutsch|Schweizerdeutsch|Khmer|Lautschrift`). Neue Wörter am Ende eines Themas anfügen, sonst verschiebt sich der gespeicherte Fortschritt.
- `build.py`: erzeugt daraus `words.js` und `audio.mp3` (braucht `pip install edge-tts`)

Lokal starten: `python3 -m http.server`, dann `http://localhost:8000` öffnen.
