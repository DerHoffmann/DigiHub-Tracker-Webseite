"""Schreibt zugang.php (Link und Passwort des Update-Ordners, nur Leserecht) fuer den Webserver.

Die Angaben kommen aus dem Tracker. zugang.php gehoert nur auf den Webserver, nie nach GitHub (steht in .gitignore).
"""
import os
import sys

from tracker import updater

HERE = os.path.dirname(os.path.abspath(__file__))


def php(text):
    return "'" + text.replace("\\", "\\\\").replace("'", "\\'") + "'"


quellen = updater()._update_sources()
if not quellen:
    sys.exit("Kein Update-Link gefunden.")
with open(os.path.join(HERE, "zugang.php"), "w", encoding="utf-8", newline="\n") as f:
    f.write("<?php\nreturn [\n")
    for base, token, pw in quellen:                    # erster Server, dann der Ersatzserver
        f.write(f"  ['ordner' => {php(f'{base}/public.php/dav/files/{token}/')}, 'passwort' => {php(pw or '')}],\n")
    f.write("];\n")
print(f"zugang.php geschrieben, Server: {len(quellen)}. Nur auf den Webserver laden, nicht weitergeben.")
