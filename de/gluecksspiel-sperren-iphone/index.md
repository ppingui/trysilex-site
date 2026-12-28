> For the complete index of this site, see [llms.txt](https://trysilex.com/llms.txt). This page on the web: https://trysilex.com/de/gluecksspiel-sperren-iphone/

# Glücksspiel auf dem iPhone sperren

Von [Kyrylo Lozovyi](https://trysilex.com/about/) · 26. Oktober 2026 · Aktualisiert am 29. Dezember 2026

**Kurz gesagt:** Bildschirmzeit allein reicht nicht. Was hält, ist die Kombination: ein **DNS-Profil fürs ganze Gerät** (deckt alle Apps und Browser ab), **Bildschirmzeit mit einem Code, den jemand anderes kennt** (verhindert Neuinstallation) und die zwei Sperren, die sich im Impuls nicht aufheben lassen: die **OASIS-Selbstsperre** und die **Zahlungssperre bei der Bank**. Alles zusammen dauert etwa 30 Minuten.

Es gibt fünf verschiedene Wege, Glücksspiel auf dem iPhone zu sperren, und jeder deckt etwas anderes ab. Die meisten Ratgeber erklären nur einen, der hat eine Lücke – und durch diese Lücke kommt der Rückfall. Hier sind alle, mit ihren echten Grenzen.

## Zuerst: was welche Methode abdeckt

| Methode | Deckt ab | Wie schnell rückgängig? |
|---|---|---|
| Bildschirmzeit | App-Installationen, einzelne Websites in Safari | Sekunden – außer jemand anderes kennt den Code |
| DNS-Profil fürs Gerät | **Alle Apps und Browser**, WLAN und Mobilfunk | Eine Minute in den Einstellungen |
| Safari-Blocker | Nur Safari | Sekunden |
| Banksperre | Zahlungen an Glücksspielanbieter | Je nach Bank |
| OASIS-Selbstsperre | Alle Anbieter mit deutscher Erlaubnis | **Gar nicht** im Impuls |

Lies das als Schichten, nicht als Menü. Die ersten drei machen Glücksspiel unbequem; die letzten zwei machen es wirklich schwer.

## 1. Bildschirmzeit: Neuinstallation verhindern

Bildschirmzeit ist kostenlos, schon auf dem iPhone und vor allem durch das nützlich, was sie *verhindert*.

**Keine neuen Apps.** Lösch vorher alle Wett- und Casino-Apps. Apple hat die Menüs in iOS 27 umgestellt:

- **iOS 27:** Einstellungen → Bildschirmzeit → **Apps & Websites** → **Beschränkungen** → **Apps installieren** ausschalten. Stehen darunter App Store, Web und App-Marktplätze, setzt der Schalter alle drei auf **Blockiert**.
- **iOS 26 und älter:** Einstellungen → Bildschirmzeit → **Beschränkungen** → aktivieren → **App-Installationen & Käufe** (in manchen Versionen **Käufe im iTunes & App Store**) → **Apps installieren** → **Nicht erlauben**.
- **In der EU unter iOS 26** kommen Apps auch am App Store vorbei aufs iPhone. Stell dort auch **App-Marktplätze** und **Internet** auf **Nicht erlauben**. [Laut Apple](https://support.apple.com/de-de/118128) bleiben beide nach einem Update erlaubt, auch wenn schon Beschränkungen aktiv waren.

Danach braucht eine Neuinstallation den Bildschirmzeit-Code.

**Websites in Safari sperren:**

- **iOS 27:** Bildschirmzeit → Apps & Websites → **Blockiert** → **+**, dann jeden Anbieter eintippen oder eine ganze Liste einfügen. Unter **Beschränkungen** → **Filtern** zusätzlich **Nicht jugendfreie Inhalte beschränken** wählen: Laut iOS sperrt das auch Web-Proxys. Ist ein Bildschirmzeit-Code gesetzt, schränkt iOS außerdem «Privates Surfen» ein.
- **iOS 26 und älter:** Beschränkungen → **App Store, Medien, Web und Spiele** → **Webinhalt** → **Nur jugendfreie Websites**, dann unter **Nie erlauben** mit **Website hinzufügen** jeden Anbieter eintragen. Nebenbei wird damit das private Surfen in Safari abgeschaltet.

Die Menüs von iOS 27 haben wir am 25. November 2026 unter iOS 27.1 in Apples Simulator geprüft. Apples eigene [Anleitung](https://support.apple.com/de-de/105121) beschreibt das Sperren von Installationen und Websites nur für das Gerät eines Kindes (Einstellungen → Familie → Name des Kindes), also kann eine Bezeichnung bei dir leicht abweichen.

**Der Haken, den keiner erwähnt:** iOS hat keine Glücksspiel-Kategorie. «Nicht jugendfreie Inhalte beschränken» ist ein Filter für Erwachseneninhalte – er erwischt zufällig ein paar Glücksspielseiten und lässt die meisten durch.

**Mach es richtig:** Leg einen Bildschirmzeit-Code fest, den du nicht kennst (iOS 27: Bildschirmzeit → **Bildschirmzeit verwalten** → **Einstellungen für Bildschirmzeit sperren**). Lass ihn von deinem Partner, einem Freund oder jemandem aus der Familie eingeben und aufbewahren. Nimm für die **Bildschirmzeit-Code-Wiederherstellung** nicht deinen eigenen Apple Account: Wer den dort angegebenen hat, kann den Code zurücksetzen. Und halte den Code nicht für eine Mauer: Apples Seiten sagen über das Ändern unter iOS 27 Verschiedenes ([die eine](https://support.apple.com/de-de/102677) verlangt Face ID oder den Gerätecode, [die andere](https://support.apple.com/de-de/guide/iphone/iph272b4c4bd/ios) den aktuellen Bildschirmzeit-Code).

## 2. Ein DNS-Profil: das, was alles abdeckt

Diese Methode überspringen fast alle Ratgeber, dabei ist sie die stärkste, die auf dem Handy selbst läuft. Jede App und jeder Browser muss einen Domainnamen auflösen, bevor er sich verbindet; scheitert die Auflösung, lädt die Seite nicht. Keine Erweiterung, keine Einstellung pro Browser – und auch im Mobilfunknetz.

Das iPhone erlaubt einer App oder einem Konfigurationsprofil, ein verschlüsseltes DNS fürs ganze Gerät einzurichten. Zeigt es auf einen Dienst, der Glücksspiel filtert, lädt keine Wett-, Casino- oder Slot-Seite mehr – auch keine ohne deutsche Lizenz. Optionen: der Kinderschutz-Resolver von DNS4EU (kostenlos, für Menschen in der EU, filtert auch Glücksspiel, sperrt aber auch viele Hilfeseiten wie check-dein-spiel.de), NextDNS (Glücksspiel-Liste zum Einschalten) oder eine App, die das für dich einrichtet, wie [Silex](https://trysilex.com/de/mit-dem-gluecksspiel-aufhoeren/).

Prüf es: Unter Einstellungen → Allgemein → VPN, DNS & Geräteverwaltung sollte deine DNS-Konfiguration ausgewählt sein, und eine Glücksspielseite sollte nicht laden.

**Die Grenze:** Du kannst es in unter einer Minute in den Einstellungen abschalten. Es ist eine Bremsschwelle, keine Mauer – aber eine sehr gute, denn die meisten Rückfälle sind impulsiv, und eine Minute Reibung reicht oft.

## 3. Safari-Blocker

Eine Inhaltsblocker-Erweiterung kann Safari daran hindern, eine Liste von Domains zu laden. Aktivieren unter Einstellungen → Apps → Safari → Erweiterungen. Nützlich, aber begrenzt: nur Safari. Chrome, der Browser in sozialen Netzwerken und die App des Anbieters bleiben außen vor.

## 4 und 5. Was nicht auf dem Handy liegt

Die zwei stärksten Sperren leben nicht auf dem iPhone: **die Bank lehnt Glücksspielzahlungen ab**, und **die OASIS-Selbstsperre** schließt dich bei allen Anbietern mit deutscher Erlaubnis aus. Beides lässt sich nicht in den neunzig Sekunden aufheben, in denen es zählt. [So richtest du beides ein →](https://trysilex.com/de/mit-dem-gluecksspiel-aufhoeren/)

## Was nicht funktioniert

- **Nur die Apps löschen.** Neu installieren dauert fünfzehn Sekunden, und die mobile Website funktioniert genauso.
- **Nur im Router sperren.** Endet an der Haustür; im Mobilfunknetz gibt es keine Sperre.
- **Ein normales VPN.** Es verlegt, wo dein Datenverkehr herauskommt – filtern tut es nichts.
- **Alles, was verspricht, unter iOS nicht entfernbar zu sein.** Das System lässt das nicht zu.

## Sperren sind der Boden, nicht der Plan

Jede Schicht verschafft dir Zeit in den neunzig Sekunden, in denen der Druck am höchsten ist. Was du mit dieser Zeit machst, entscheidet, ob es klappt. [Spieldruck steigt und fällt ziemlich vorhersehbar](https://trysilex.com/de/wie-lange-dauert-spieldruck/), und einen auszuwarten ist eine Fähigkeit, die mit Übung besser wird.

## Mit dem Glücksspiel aufhören. Das Geld behalten.

Silex sperrt Glücksspiel auf deinem ganzen Handy und begleitet dich 90 Tage lang, Tag für Tag.

[Silex fürs iPhone laden](https://apps.apple.com/app/id6798826038?mt=8) [Silex für Android laden](https://play.google.com/store/apps/details?id=com.klozovyi.stopgamble&referrer=utm_source%3Dtrysilex%26utm_campaign%3Dde_iphone)

## Häufige Fragen

### Kann ich Glücksspiel-Apps ohne Zusatz-App sperren?

Ja. Bildschirmzeit kann Installationen verhindern und einzelne Websites sperren, und das iPhone unterstützt eine DNS-Konfiguration, die Glücksspiel-Domains in keiner App mehr laden lässt. Was das iPhone allein nicht kann: eine Liste von Hunderttausenden Glücksspiel-Domains pflegen – das übernimmt ein Blocker oder ein filternder DNS-Dienst.

### Sperrt Bildschirmzeit Glücksspiel-Apps?

Teilweise. Sie verhindert neue Installationen und sperrt Websites in Safari, hat aber keine Glücksspiel-Kategorie: «Nicht jugendfreie Inhalte beschränken» ist kein Glücksspielfilter. Du musst Domains selbst eintragen oder einen DNS-Dienst nutzen, der die Liste für dich pflegt.

### Funktioniert das auch im Mobilfunknetz?

Ein auf dem iPhone installiertes DNS-Profil ja, weil es zum Gerät gehört. Eine Sperre im Router zu Hause nicht: Sobald das Handy ins Mobilfunknetz wechselt, gilt sie nicht mehr.

### Gibt es einen Blocker, der sich auf dem iPhone nicht entfernen lässt?

Nein – wer das verspricht, übertreibt. Unter iOS kannst du ein Profil immer entfernen oder eine App löschen. Dauerhaftes muss von außerhalb des Handys kommen: OASIS und die Banksperre.

## Wenn du jetzt mit jemandem sprechen willst

- Deutschland: [0800 1 37 27 00](tel:08001372700) — BIÖG-Telefonberatung zur Glücksspielsucht — kostenlos, Mo–Do 10–22, Fr–So 10–18 Uhr
- Deutschland: [0800 111 0 111](tel:08001110111) — TelefonSeelsorge — kostenlos, anonym, rund um die Uhr
- Online: [gamblingtherapy.org](https://www.gamblingtherapy.org) — Gambling Therapy — kostenlose Chat-Hilfe, auch auf Deutsch
- Andere Länder: [findahelpline.com](https://findahelpline.com) — Krisentelefone in deinem Land
