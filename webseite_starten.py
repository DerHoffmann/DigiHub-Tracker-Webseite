"""Zeigt die Webseite lokal an (nur auf diesem PC). Start: webseite_starten.bat. Ende: exit eintippen oder Strg+C."""
import functools
import http.server
import json
import os
import sys
import threading
import webbrowser

ORDNER = os.path.dirname(os.path.abspath(__file__))


def neueste():
    """Wie latest.php, nur zum Testen: fragt wie der Tracker selbst nach der neuesten Version. Ohne Download-Adressen."""
    try:
        sys.path[:0] = [os.path.dirname(ORDNER)]
        from scripte import updater
        j = updater._nc_get("latest.json").json()
        mac = j.get("macos") or {}
        quellen = {"windows": j.get("windows"), "linux": j.get("linux"), "mac_arm64": mac.get("arm64"), "mac_x86_64": mac.get("x86_64")}
        return {"version": j["version"], "datum": j.get("date", ""),
                "dateien": {k: {"url": "", "groesse": d.get("size", 0)} for k, d in quellen.items() if d}}
    except Exception:
        return {"fehler": "nicht erreichbar"}


class Seite(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")     # Aenderungen sind nach F5 sofort zu sehen
        super().end_headers()

    def do_GET(self):
        if self.path.split("?")[0] != "/latest.php":
            return super().do_GET()
        body = json.dumps(neueste()).encode()              # auf diesem PC gibt es kein PHP
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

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
