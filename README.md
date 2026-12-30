# NOVA AI 3.2

## [🚀 NOVA direkt im Browser starten](https://brunoido90.github.io/NOVA-AI/)

Für die Grundfunktionen brauchst du weder eine Installation noch ein GitHub-Konto. Öffne den Link auf deinem Computer, Tablet oder Smartphone. Den Quellcode musst du nicht herunterladen.

**Zum Ausprobieren** schreibe „Quiz“ oder stelle eine Frage zu einem Begriff aus den Online-Quellen.

Chatnachrichten werden nicht als Wissensquelle übernommen. Frühere Chatnotizen bleiben als Archiv im Browser und sind von der Suche und dem Begriffsnetz ausgeschlossen. Hochgeladene Dateien und eigene Rechner bleiben lokal.

### Lokale Chatmodelle mit Ollama

Unter **Gespräch & KI → Ollama · Uncensored** stehen ausschließlich diese vier Modelle zur Wahl. Die Bezeichnung stammt aus dem Ollama-Katalog. Wie ein Modell antwortet, kann variieren.

- [dolphin-phi](https://ollama.com/library/dolphin-phi) mit `ollama pull dolphin-phi`
- [dolphin-mistral](https://ollama.com/library/dolphin-mistral) mit `ollama pull dolphin-mistral`
- [dolphin-mixtral](https://ollama.com/library/dolphin-mixtral) mit `ollama pull dolphin-mixtral`
- [llama2-uncensored](https://ollama.com/library/llama2-uncensored) mit `ollama pull llama2-uncensored`

Starte [Ollama](https://ollama.com/) lokal und führe den Befehl für dein gewünschtes Modell aus. Wähle es dann in NOVA aus. NOVA prüft den lokalen Namen mit dem Tag `latest` auf 127.0.0.1 an Port 11434. Verwende Originalmodelle, da umbenannte Modelle denselben Namen tragen können.

Bei Verbindungsproblemen prüfe die [Freigabe](https://docs.ollama.com/faq) für https://brunoido90.github.io. Sie gilt für alle Seiten dieses Ursprungs. Halte den Dienst lokal und vermeide pauschale Freigaben. Der Dienst erhält Nachrichten, Gesprächskontext und passende Textauszüge.

### Gespräche ausprobieren

Im Gesprächsmodus kannst du direkt nachhaken.

- „Was sind 15 Prozent von 80?“ → „Und das mal 3?“ rechnet mit dem letzten Ergebnis weiter. Nutze dafür Ziffern. Ein neuer Chat setzt das Ergebnis zurück.
- „Was gibt es Neues?“ zeigt Überschriften aus dem letzten Nachrichtenabruf. „Woher weißt du das?“ ruft die verlinkten Fundstellen der Antwort auf.
- „Was kannst du?“ zeigt eine kurze Hilfe. Uhrzeit und Datum richten sich nach deinem Gerät.

Beim Sprechen wartet NOVA in unterstützten Browsern nach einem erkannten Satz etwa anderthalb Sekunden auf eine Fortsetzung. Bei langen Antworten bleibt der vollständige Text im Chat sichtbar.

### NOVAs Sprachmodell

NOVA lädt ihr [Wortfolgemodell](https://brunoido90.github.io/NOVA-AI/nova-model.json) automatisch von GitHub Pages. Der GitHub-Workflow trainiert es etwa alle sechs Stunden aus den aktuell gesammelten öffentlichen Überschriften und Wikipedia-Auszügen. Es zählt Wörter und Wortpaare und schätzt, wie wahrscheinlich ein Wort auf ein anderes folgt. NOVA bewertet damit passende Textstellen. Das Modell kann keine freien Texte wie ein großes Sprachmodell erzeugen.

Ohne verbundenes Modell antwortet der Basisdialog mit Gesprächsmustern und Auszügen. **Quellensuche** zeigt die direkten Treffer.

NOVA gewichtet bekannte Wortpaare aus deinen eigenen Eingaben innerhalb der letzten 100 Chatnachrichten lokal. **Neuer Chat** löscht den Verlauf und setzt diese Anpassung zurück. Das öffentliche Modell erhält keine Chatbeiträge. Sprachdienste können Audio unabhängig davon online verarbeiten.

### NOVA Voice

Im Textchat bleiben Antworten stumm. Mit **Vorlesen** hörst du die letzte Antwort auf Wunsch.

Tippe auf **🎙 Sprechen**, bestätige den Sprachmodus und erlaube bei Bedarf den Mikrofonzugriff. Sobald „Ich höre zu …“ erscheint, stelle deine Frage. NOVA sendet die erkannte Frage automatisch ab, spricht die Antwort oder den ersten Treffer und hört anschließend wieder zu. Zum Beenden drückst du **Stopp** oder Escape. Während NOVA zuhört, kannst du auch „Stopp“ sagen. Beim Verlassen des Tabs endet der Sprachmodus.

Der Browser kann Audio online verarbeiten. Der Chatverlauf bleibt lokal gespeichert. Spracherkennung und Stimmen hängen vom Gerät ab. Ohne passende Stimme erscheint die Antwort als Text. Unter **NOVA Voice · Stimme** kannst du die Stimme testen, das Tempo ändern und bei Bedarf Online-Stimmen zulassen, die Antworttexte an Sprachdienste senden können.

### Online-Wissen nutzen

1. Öffne das Lernzentrum in der Seitenleiste (auf dem Handy über ☰).
2. Das Online-Wissen ist immer aktiv. Unter **Quellen ansehen** findest du den letzten Stand und einen Themenfilter.
3. Frage nach einem Begriff aus einer Überschrift. Öffne die verlinkten Originalquellen, um Angaben zu vergleichen.

GitHub Actions ruft etwa alle sechs Stunden wechselnde Wikipedia-Auszüge und Schlagzeilen öffentlicher Feeds ab. Der Zeitplan läuft auch bei ausgeschaltetem Computer. Einzelne Quellen können ausfallen. Der Cache kann ablaufen. [Wikipedia-Lizenz und Namensnennung über die jeweilige Artikelhistorie](https://creativecommons.org/licenses/by-sa/4.0/).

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

NOVA berechnet das Netz lokal aus Dokumenten, eigenen Rechnern und den verfügbaren Online-Beiträgen. Beim Löschen oder Auslaufen von Quellen entfallen deren Beiträge. Zum Schutz des Browser-Speichers ist das Netz auf 60.000 verschiedene Verbindungen begrenzt. Die Gewichte beschreiben gemeinsames Auftreten, keine geprüften Fakten oder trainierten Modellparameter.
