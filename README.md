# NOVA AI

## [🚀 NOVA direkt im Browser starten](https://brunoido90.github.io/NOVA-AI/)

Du brauchst weder eine Installation noch ein GitHub-Konto. Öffne den Link auf deinem Computer, Tablet oder Smartphone. Den Quellcode musst du nicht herunterladen.

**Zum Ausprobieren** klickst du auf „Beispielnotiz ausprobieren“ und sendest die vorbereitete Frage ab. NOVA zeigt dir die passende Textstelle aus deiner Bibliothek.

Für eigene Inhalte kannst du Dateien hinzufügen oder eine Nachricht mit „Merke dir …“ beginnen. Deine Notizen und dein Chatverlauf werden in diesem Browser gespeichert.

Die Quellensuche startet automatisch. Die optionale Browser-KI hängt von deinem Browser und Gerät ab und kann einen zusätzlichen Modell-Download erfordern.

### Online-Wissen nutzen

1. Öffne das Lernzentrum in der Seitenleiste (auf dem Handy über ☰).
2. Das Online-Wissen ist immer aktiv. Unter **Quellen ansehen** findest du den letzten Stand und einen Themenfilter.
3. Frage nach einem Begriff aus einer Überschrift. Öffne die verlinkten Originalquellen, um Angaben zu vergleichen.

GitHub Actions ruft etwa alle sechs Stunden wechselnde Wikipedia-Auszüge und Schlagzeilen öffentlicher Feeds ab. Der Zeitplan läuft auch bei ausgeschaltetem Computer. Einzelne Quellen können ausfallen. Der Cache hält bis zu 280 Feed-Einträge sowie Wikipedia-Artikel vor und entfernt seit 30 Tagen nicht mehr abgerufene Einträge. [Wikipedia-Lizenz und Namensnennung über die jeweilige Artikelhistorie](https://creativecommons.org/licenses/by-sa/4.0/).

NOVA lädt den Index beim Öffnen automatisch und danach alle sechs Stunden. Fragen und private Dokumente werden für die Recherche nicht hochgeladen. Bereits angezeigte Treffer bleiben im Chat. Die Suche nutzt einen regelmäßig aktualisierten Index. Sie trainiert keine Modellgewichte und prüft Aussagen nicht automatisch auf Wahrheit.

### Automatische Sucherweiterungen

Bei jedem erfolgreichen Abruf erzeugt NOVA aus öffentlichen Beiträgen ein neues Suchmodul für Wortformen und alternative Schreibweisen wie „ä“ und „ae“. GitHub Actions prüft die erzeugten Regeln vor der Veröffentlichung. Im Lernzentrum ist die Anzahl der Regeln sichtbar. Es gibt keinen Schalter dafür.

Der Generator ist auf die öffentliche Suche begrenzt. Er verarbeitet keine privaten Notizen und ändert weder den übrigen Quellcode noch Berechtigungen. Bei einem fehlgeschlagenen Build bleibt die zuletzt veröffentlichte Version online.

### Eigene Funktionen lernen

Schreibe im Chat **Lerne Quadrat: 1=1; 2=4; 3=9** und anschließend **Quadrat 7**. NOVA sucht eine Formel, die zu allen Beispielen passt. Sie prüft x, x², x³, √x, |x| und 1/x mit einem Faktor und einer addierten Zahl. Mehrere Formeln können dieselben Beispiele erklären. Prüfe das Ergebnis mit zusätzlichen Werten.

**Funktionen** zeigt deine lokalen Rechner. **Vergiss Funktion Quadrat** entfernt den Rechner, der Chatverlauf bleibt erhalten.

Mit **Quiz** erzeugst du aus einem verfügbaren Wikipedia-Text einen Lückentext. Schreibe **Antwort: dein Begriff** oder **Lösung** für die Auflösung mit Originalquelle.

### Synapsen

Schreibe **Synapsen zu ESP32** oder gib in der Seitenleiste einen Begriff ein. NOVA zeigt bis zu sechs verwandte Begriffe mit ihrem Gewicht. Ein Paar zählt einmal pro Satz, wenn die Wörter höchstens vier Positionen auseinanderliegen, nachdem häufige Füllwörter entfernt wurden. Wiederholungen in anderen Sätzen verstärken die Verbindung. Das hilft, gleichwertige Suchtreffer zu sortieren.

NOVA berechnet das Netz lokal aus Notizen, Dokumenten, eigenen Rechnern und den verfügbaren Online-Beiträgen. Beim Löschen oder Auslaufen von Quellen entfallen deren Beiträge. Zum Schutz des Browser-Speichers ist das Netz auf 60.000 verschiedene Verbindungen begrenzt. Die Gewichte beschreiben gemeinsames Auftreten, keine geprüften Fakten oder trainierten Modellparameter.
