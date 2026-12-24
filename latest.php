<?php
/* Liest latest.json aus der Nextcloud und gibt der Webseite Version, Dateien und Download-Adressen.
   Ein Browser darf die Nextcloud von einer anderen Adresse aus nicht selbst lesen, deshalb dieser Umweg.

   HIER EINTRAGEN: ein OEFFENTLICHER Link auf den Ordner, nur Leserecht, ohne Passwort.
   Niemals den Link zum Hochladen oder den Link mit Passwort aus dem Tracker nehmen: Diese Adresse sieht jeder. */
$FREIGABE = "";                      // z. B. https://cloud.example.org/s/AbCdEf123456

$MERKEN = 600;                       // Sekunden: so oft wird hoechstens nachgefragt
header("Content-Type: application/json; charset=utf-8");
header("Cache-Control: no-store");

function ende($daten) {
    echo json_encode($daten, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    exit;
}

if (!preg_match('~^(https://.+?)(?:/index\.php)?/s/([A-Za-z0-9]+)/?$~', $FREIGABE, $m)) {
    ende(["fehler" => "nicht eingerichtet"]);
}
$ordner = $m[1] . "/public.php/dav/files/" . $m[2] . "/";
$merk = sys_get_temp_dir() . "/digihub_latest_" . md5($FREIGABE) . ".json";
$text = is_file($merk) && time() - filemtime($merk) < $MERKEN ? file_get_contents($merk) : false;

if ($text === false) {
    $c = curl_init($ordner . "latest.json");
    curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_TIMEOUT => 8,
        CURLOPT_USERAGENT => "DigiHubTracker-Webseite", CURLOPT_HTTPHEADER => ["X-Requested-With: XMLHttpRequest"]]);
    $neu = curl_exec($c);
    $gut = $neu !== false && curl_getinfo($c, CURLINFO_HTTP_CODE) === 200 && is_array(json_decode($neu, true));
    if ($gut) {
        $text = $neu;
        @file_put_contents($merk, $neu, LOCK_EX);
    } elseif (is_file($merk)) {      // Nextcloud gerade nicht erreichbar: letzten bekannten Stand zeigen
        $text = file_get_contents($merk);
    }
}

$j = json_decode((string)$text, true);
$version = is_array($j) ? (string)($j["version"] ?? "") : "";
if (!preg_match('/^\d+(\.\d+)+$/', $version)) {
    ende(["fehler" => "nicht erreichbar", "ordner" => $FREIGABE]);
}
$dateien = [];
$quellen = ["windows" => $j["windows"] ?? null, "linux" => $j["linux"] ?? null,
    "mac_arm64" => $j["macos"]["arm64"] ?? null, "mac_x86_64" => $j["macos"]["x86_64"] ?? null];
foreach ($quellen as $name => $d) {
    if (is_array($d) && preg_match('/^DigihubTracker[A-Za-z0-9._-]+$/', (string)($d["file"] ?? ""))) {
        $dateien[$name] = ["url" => $ordner . rawurlencode($d["file"]), "groesse" => (int)($d["size"] ?? 0), "sha256" => (string)($d["sha256"] ?? "")];
    }
}
ende(["version" => $version, "datum" => (string)($j["date"] ?? ""), "dateien" => $dateien]);
