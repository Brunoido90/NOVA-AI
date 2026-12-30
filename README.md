# NOVA AI 3.1

## [🚀 NOVA direkt im Browser starten](https://brunoido90.github.io/NOVA-AI/)

Du brauchst weder eine Installation noch ein GitHub-Konto. Öffne den Link auf deinem Computer, Tablet oder Smartphone. Den Quellcode musst du nicht herunterladen.

**Zum Ausprobieren** schreibe „Quiz“ oder stelle eine Frage zu einem Begriff aus den Online-Quellen.

Chatnachrichten werden nicht als Wissensquelle übernommen. Frühere Chatnotizen bleiben als Archiv im Browser und sind von der Suche und dem Begriffsnetz ausgeschlossen. Hochgeladene Dateien und eigene Rechner bleiben lokal.

### Freie Gespräche auf dem eigenen Gerät

Öffne **Gespräch & KI** in der Seitenleiste. Auf dem Handy erreichst du sie über ☰.

- **Automatisch · sparsam** nutzt eine bereits verfügbare Geräte-KI oder den deutschsprachigen Basisdialog.
- **Im Browser** stehen Qwen 2.5 mit 0.5B, 1.5B und 3B sowie Hermes 3 mit 8B zur Wahl. Beginne bei wenig Speicher mit 0.5B. [WebLLM](https://webllm.mlc.ai/) benötigt WebGPU und freien Grafikspeicher. NOVA zeigt vor dem Download die geschätzte Größe an. Warte, bis oben der Modellname erscheint. Die Auswahl gilt für diese Sitzung.
- **Ollama oder LM Studio** benötigen einen laufenden lokalen Server auf 127.0.0.1 mit Port 11434 bzw. 1234. Wähle unter **Verarbeitung** den Dienst, klicke auf **Modelle suchen** und wähle ein lokal ausgeführtes Chatmodell. Der Dienst erhält auch Gesprächskontext und passende Dateiauszüge. Verwende keine Cloud-Weiterleitung.
- Für weniger gefilterte Antworten kannst du in Ollama [Dolphin Mistral](https://ollama.com/library/dolphin-mistral) separat mit `ollama pull dolphin-mistral` laden. Das Antwortverhalten hängt vom Modell ab.
- Bei Verbindungsproblemen prüfe die [Ollama-Freigabe](https://docs.ollama.com/faq) für den Ursprung `https://brunoido90.github.io`. Die Freigabe gilt für alle Seiten dieses Ursprungs. Halte den Server lokal und vermeide pauschale Freigaben. NOVA unterstützt keine Serveranmeldung. Falls der Browser den Zugriff sperrt, nutze ein Browsermodell.
- Bei lokaler KI kannst du den Antwortstil und die Sprache auswählen. Die Spracheinstellung gilt auch für das Mikrofon. Verfügbare Stimmen hängen vom Gerät ab. Der Textchat bleibt stumm.

Das ausgewählte Browsermodell verarbeitet gekürzte Nachrichten, bis zu zwei ältere thematisch passende Fragen und relevante Textauszüge lokal. Die Bibliothek für die Ausführung wird über jsDelivr eingebunden. Externer Code hat Zugriff auf die Seite. Für vertrauliche Inhalte solltest du das berücksichtigen. Das kleine Modell kann Fehler machen.

Mit **Vergleiche Quellen zu Raumfahrt** erhältst du Fundstellen verschiedener Anbieter im aktuellen Index. Die Ausgabe kennzeichnet reine Überschriften. Sie ersetzt keine Faktenprüfung. Unter **Synapsen** kannst du Begriffe eingeben und im Netz weitere Begriffe anklicken.

### Gespräche ausprobieren

Im Gesprächsmodus kannst du direkt nachhaken.

- „Was sind 15 Prozent von 80?“ → „Und das mal 3?“ rechnet mit dem letzten Ergebnis weiter. Nutze dafür Ziffern. Ein neuer Chat setzt das Ergebnis zurück.
- „Was gibt es Neues?“ zeigt Überschriften aus dem letzten Nachrichtenabruf. „Woher weißt du das?“ ruft die verlinkten Fundstellen der Antwort auf.
- „Was kannst du?“ zeigt eine kurze Hilfe. Uhrzeit und Datum richten sich nach deinem Gerät.

Beim Sprechen wartet NOVA in unterstützten Browsern nach einem erkannten Satz etwa anderthalb Sekunden auf eine Fortsetzung. Bei langen Antworten bleibt der vollständige Text im Chat sichtbar.

### NOVAs Sprachmodell

NOVA lädt ihr [Wortfolgemodell](https://brunoido90.github.io/NOVA-AI/nova-model.json) automatisch von GitHub Pages. Der GitHub-Workflow trainiert es etwa alle sechs Stunden aus den aktuell gesammelten öffentlichen Überschriften und Wikipedia-Auszügen. Es zählt Wörter und Wortpaare und schätzt, wie wahrscheinlich ein Wort auf ein anderes folgt. NOVA bewertet damit passende Textstellen. Das Modell kann keine freien Texte wie ein großes Sprachmodell erzeugen.

Im Modus **Gespräch** nutzt NOVA zusätzlich eine bereits verfügbare deutsche Geräte-KI, wenn der Browser sie anbietet. Andernfalls antwortet der Basisdialog mit Gesprächsmustern und Auszügen. **Quellensuche** zeigt die direkten Treffer.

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
