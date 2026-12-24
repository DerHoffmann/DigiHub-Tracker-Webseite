<?php
/* Verbindet die Webseite mit dem Update-Ordner in der Nextcloud.
     latest.php                  -> Version, Datum und Dateien als JSON (aus latest.json)
     latest.php?datei=windows    -> reicht das aktuelle Paket durch (windows, linux, mac_arm64, mac_x86_64)
   Link und Passwort stehen nur in zugang.php auf dem Webserver. Besucher bekommen sie nie zu sehen.
   In zugang.php stehen ein oder zwei Server. Der zweite springt ein, wenn der erste nicht antwortet.
   zugang.php erzeugen: python webseite/zugang_erstellen.py */

const MERKEN = 600;                  // Sekunden: so oft wird latest.json hoechstens neu geholt

function ende($daten, $code = 200) {
    http_response_code($code);
    header("Content-Type: application/json; charset=utf-8");
    header("Cache-Control: no-store");
    echo json_encode($daten, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

$server = is_file(__DIR__ . "/zugang.php") ? include __DIR__ . "/zugang.php" : null;
if (!is_array($server) || empty($server[0]["ordner"])) {
    ende(["fehler" => "nicht eingerichtet"], 503);
}

function verbindung($z, $name) {
    $c = curl_init($z["ordner"] . rawurlencode($name));
    curl_setopt_array($c, [CURLOPT_USERPWD => "anonymous:" . $z["passwort"], CURLOPT_HTTPAUTH => CURLAUTH_BASIC, CURLOPT_CONNECTTIMEOUT => 6,
        CURLOPT_USERAGENT => "DigiHubTracker-Webseite", CURLOPT_HTTPHEADER => ["X-Requested-With: XMLHttpRequest"]]);
    return $c;
}

function gueltig($text) {
    $j = json_decode((string)$text, true);
    return is_array($j) && preg_match('/^\d+(\.\d+)+$/', (string)($j["version"] ?? "")) ? $j : null;
}

function neueste($server) {
    $merk = sys_get_temp_dir() . "/digihub_latest_" . md5($server[0]["ordner"]) . ".json";
    if (is_file($merk) && time() - filemtime($merk) < MERKEN) {
        $text = file_get_contents($merk);
    } else {
        $text = "";
        foreach ($server as $z) {
            $c = verbindung($z, "latest.json");
            curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 12]);
            $t = curl_exec($c);
            if ($t !== false && curl_getinfo($c, CURLINFO_HTTP_CODE) === 200 && gueltig($t)) {
                $text = $t;
                @file_put_contents($merk, $text, LOCK_EX);
                break;
            }
        }
        if ($text === "" && is_file($merk)) {      // kein Server erreichbar: letzter bekannter Stand
            $text = file_get_contents($merk);
        }
    }
    $j = gueltig($text);
    if (!$j) {
        return null;
    }
    $dateien = [];
    foreach (["windows" => $j["windows"] ?? null, "linux" => $j["linux"] ?? null,
              "mac_arm64" => $j["macos"]["arm64"] ?? null, "mac_x86_64" => $j["macos"]["x86_64"] ?? null] as $k => $d) {
        if (is_array($d) && preg_match('/^DigihubTracker[A-Za-z0-9._-]+$/', (string)($d["file"] ?? ""))) {
            $dateien[$k] = ["name" => $d["file"], "groesse" => (int)($d["size"] ?? 0)];
        }
    }
    return ["version" => $j["version"], "datum" => (string)($j["date"] ?? ""), "dateien" => $dateien];
}

$n = neueste($server);
if (!$n) {
    ende(["fehler" => "nicht erreichbar"], 503);
}
if (!isset($_GET["datei"])) {
    foreach ($n["dateien"] as $k => &$d) {
        $d["url"] = "latest.php?datei=" . $k;
    }
    unset($d);
    ende($n);
}

/* Nur Pakete aus latest.json, nie ein Dateiname vom Besucher */
$d = is_string($_GET["datei"]) ? ($n["dateien"][$_GET["datei"]] ?? null) : null;
if (!$d) {
    ende(["fehler" => "gibt es nicht"], 404);
}
@set_time_limit(0);
while (ob_get_level()) {
    ob_end_clean();
}
$los = false;
$senden = function ($c, $stueck) use (&$los, $d) {
    if (!$los) {
        if (curl_getinfo($c, CURLINFO_HTTP_CODE) !== 200) {
            return 0;                // Fehlerseite nicht als Paket ausliefern
        }
        $los = true;
        header("Content-Type: application/octet-stream");
        header('Content-Disposition: attachment; filename="' . $d["name"] . '"');
        header("Cache-Control: no-store");
        $len = (int)curl_getinfo($c, CURLINFO_CONTENT_LENGTH_DOWNLOAD);
        if ($len > 0) {
            header("Content-Length: " . $len);
        }
    }
    echo $stueck;
    flush();
    return connection_aborted() ? 0 : strlen($stueck);
};
foreach ($server as $z) {            // naechster Server nur, solange noch nichts verschickt ist
    $c = verbindung($z, $d["name"]);
    curl_setopt($c, CURLOPT_WRITEFUNCTION, $senden);
    curl_exec($c);
    if ($los) {
        break;
    }
}
if (!$los) {
    ende(["fehler" => "nicht erreichbar"], 503);
}
