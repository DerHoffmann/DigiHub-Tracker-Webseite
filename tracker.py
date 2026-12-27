"""Wo das Tracker-Projekt liegt: im Ordner daneben. Liegt es woanders, die Umgebungsvariable DIGIHUB_TRACKER setzen."""
import os
import sys

TRACKER = os.environ.get("DIGIHUB_TRACKER") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "finale_DigiHub_Tracker")


def updater():
    """Der Updater des Trackers. Er kennt den Zugang zum Update-Ordner."""
    if TRACKER not in sys.path:
        sys.path.insert(0, TRACKER)
    from scripte import updater
    return updater
