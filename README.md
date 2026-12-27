# DigiHub-Tracker-Webseite

Webseite zum DigiHub Tracker, auf Deutsch und Englisch.

| Datei | Zweck |
|---|---|
| `index.html` | Hauptseite |
| `handbuch.html`, `midi-handbuch.html`, `datenschutz.html` | werden von `handbuch_bauen.py` erzeugt, nicht von Hand ändern |
| `datenschutz.md` | Text der Datenschutzerklärung |
| `latest.php` | liefert die aktuelle Version und die Downloads des Trackers |
| `video/` | Videos und Vorschaubilder |
| `midi/` | Bilder und PDFs zum Handbuch des Remote Midi Tools |
| `webseite_starten.bat` | zeigt die Seite zum Testen im eigenen Netzwerk an |

`handbuch_bauen.py`, `webseite_starten.py` und `zugang_erstellen.py` brauchen Dateien aus dem Tracker-Projekt. Dieser Ordner muss dafür als `webseite/` darin liegen.

`zugang.php` enthält die Zugangsdaten für die Downloads. Sie wird mit `zugang_erstellen.py` erzeugt, liegt nur auf dem Webserver und gehört nicht in dieses Repository.
