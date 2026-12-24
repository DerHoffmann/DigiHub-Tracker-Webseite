"""Zeigt die Webseite lokal an (nur auf diesem PC). Start: webseite_starten.bat. Ende: exit eintippen oder Strg+C."""
import functools
import http.server
import json
import os
import sys
import threading
import urllib.parse
import webbrowser

ORDNER = os.path.dirname(os.path.abspath(__file__))
SEITEN = ("/", "/index.html", "/handbuch.html", "/datenschutz.html")


def neueste():
    """Wie latest.php, nur zum Testen auf diesem PC (hier gibt es kein PHP). Der Zugang kommt aus dem Tracker."""
    j = _updater().latest_info()
    mac = j.get("macos") or {}
    quellen = {"windows": j.get("windows"), "linux": j.get("linux"), "mac_arm64": mac.get("arm64"), "mac_x86_64": mac.get("x86_64")}
    return {"version": j["version"], "datum": j.get("date", ""),
            "dateien": {k: {"name": d["file"], "groesse": d.get("size", 0)} for k, d in quellen.items() if d}}


def _updater():
    if os.path.dirname(ORDNER) not in sys.path:
        sys.path.insert(0, os.path.dirname(ORDNER))
    from scripte import updater
    return updater


class Seite(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")     # Aenderungen sind nach F5 sofort zu sehen
        super().end_headers()

    def do_GET(self):
        teile = urllib.parse.urlsplit(self.path)
        if teile.path in SEITEN:                           # nur diese Dateien, nie zugang.php
            return super().do_GET()
        if teile.path != "/latest.php":
            return self.send_error(404)
        try:
            stand = neueste()
            wahl = urllib.parse.parse_qs(teile.query).get("datei")
            if wahl and wahl[0] not in stand["dateien"]:
                return self.antwort({"fehler": "gibt es nicht"}, 404)
            quelle = _updater()._nc_get(stand["dateien"][wahl[0]]["name"], stream=True) if wahl else None
        except Exception:
            return self.antwort({"fehler": "nicht erreichbar"}, 503)
        if quelle is None:
            return self.antwort(stand)
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Disposition", f'attachment; filename="{stand["dateien"][wahl[0]]["name"]}"')
        if quelle.headers.get("Content-Length"):
            self.send_header("Content-Length", quelle.headers["Content-Length"])
        self.end_headers()
        try:
            with quelle:
                for stueck in quelle.iter_content(262144):
                    self.wfile.write(stueck)
        except (OSError, RuntimeError):
            self.close_connection = True                   # Besucher hat abgebrochen

    def antwort(self, daten, code=200):
        body = json.dumps(daten).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        self.send_error(405)

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    allow_reuse_address = False                            # sonst koennten sich zwei Fenster einen Port teilen


def main():
    for port in range(8700, 8720):
        try:
            srv = Server(("127.0.0.1", port), functools.partial(Seite, directory=ORDNER))
            break
        except OSError:
            continue
    else:
        input("Kein freier Port zwischen 8700 und 8719. Enter zum Schliessen.")
        return
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}/"
    print(f"\n  Webseite laeuft: {url}\n  Nur auf diesem PC erreichbar.\n\n  Beenden: exit eintippen oder Strg+C\n", flush=True)
    if "--kein-browser" not in sys.argv:
        webbrowser.open(url)
    try:
        while input("> ").strip().lower() not in ("exit", "quit", "ende"):
            pass
    except (KeyboardInterrupt, EOFError):
        pass
    srv.shutdown()
    srv.server_close()
    print("Beendet.")


if __name__ == "__main__":
    main()
