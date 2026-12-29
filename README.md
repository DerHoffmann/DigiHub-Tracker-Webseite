# DigiHub-Tracker-Webseite

Webseite zum DigiHub Tracker, auf Deutsch und Englisch.

| Datei | Zweck |
|---|---|
| `index.html` | Hauptseite |
| `handbuch.html`, `midi-handbuch.html`, `midi-tool.html`, `datenschutz.html` | werden von `handbuch_bauen.py` erzeugt, nicht von Hand ändern |
| `datenschutz.md` | Text der Datenschutzerklärung |
| `quellen/` | Texte der beiden Handbücher |
| `latest.php` | liefert die aktuelle Version und die Downloads des Trackers |
| `video/` | Videos und Vorschaubilder |
| `midi/` | Bilder und PDFs zum Handbuch des Remote Midi Tools |
| `webseite_starten.bat` | zeigt die Seite zum Testen im eigenen Netzwerk an |

Seiten neu bauen: `python handbuch_bauen.py`. Das geht ohne das Tracker-Projekt.

Mit `python handbuch_bauen.py --tracker` kommt das neue Handbuch aus dem Tracker-Projekt dazu. Dafür, für `zugang_erstellen.py` und für die Downloads beim Testen muss es daneben im Ordner `finale_DigiHub_Tracker` liegen. Liegt es woanders, zeigt die Umgebungsvariable `DIGIHUB_TRACKER` darauf.

Auf den Webserver gehören nur: die fünf HTML-Dateien, `latest.php`, `zugang.php`, `.htaccess`, `video/` und `midi/`.

`zugang.php` enthält die Zugangsdaten für die Downloads. Sie wird mit `zugang_erstellen.py` erzeugt, liegt nur auf dem Webserver und gehört nicht in dieses Repository.
