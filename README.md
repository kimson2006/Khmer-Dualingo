# Khmer reden

Web-App, um Khmer sprechen zu üben, von Schweizerdeutsch oder Hochdeutsch aus. Ohne Khmer-Schrift, mit Audio und Lautschrift.

- `index.html`: die App
- `words.txt`: Wortschatz (`Hochdeutsch|Schweizerdeutsch|Khmer|Lautschrift`). Neue Wörter am Ende eines Themas anfügen, sonst verschiebt sich der gespeicherte Fortschritt.
- `build.py`: erzeugt daraus `words.js` und `audio.mp3` (braucht `pip install edge-tts`)

Lokal starten: `python3 -m http.server`, dann `http://localhost:8000` öffnen.

## Als Web-App auf dem Handy

GitHub Pages einschalten (Settings, Pages, Branch `main`, Ordner `/ (root)`), dann die Adresse auf dem Handy öffnen und zum Startbildschirm hinzufügen (iPhone: Safari, Teilen; Android: Chrome, Menü). Nach dem ersten vollständigen Laden laufen die Übungen offline, die Spracherkennung braucht meist Internet. Der Fortschritt bleibt auf dem Gerät.

`manifest.webmanifest`, `sw.js` und `icons/` gehören dazu.
