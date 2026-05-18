#set page(paper: "a4", margin: 2cm)
#set text(font: "Linux Libertine", size: 11pt, lang: "pl")

#align(center)[
  #text(size: 18pt, weight: "bold")[Sprawozdanie – Zadanie 5] \
  #text(size: 14pt)[Programowanie Aplikacji Mobilnych] \
  #v(1em)
  #text(size: 12pt, weight: "medium")[Szymon Boniuk] \
  #text(size: 10pt)[Nr albumu: 337314] \
  #text(size: 10pt)[Politechnika Warszawska]
]

#v(2em)

= 1. Opis implementacji
Aplikacja została zrealizowana zgodnie ze specyfikacją. Składa się z dwóch głównych aktywności:
- *MainActivity*: Wyświetla zbiorczą listę zadań przy użyciu komponentu `ListView` i dedykowanego adaptera. Pojedynczy wiersz zawiera tytuł, termin wykonania oraz symbol graficzny określający status.
- *DetailActivity*: Prezentuje szczegółowe informacje o wybranym zadaniu (tytuł, opis, data). Aktywność umożliwia zmianę stanu (wykonane/niewykonane) za pomocą przycisków.

Komunikacja zachodzi z wykorzystaniem obiektu `Intent`, który przenosi niezbędne dane (tytuł, szczegóły, status, termin). Aplikacja implementuje mechanizm automatycznej weryfikacji daty – jeżeli termin minął, a zadanie posiadało status „niewykonane”, otrzymuje status „przeterminowane”, co dezaktywuje przyciski modyfikacji stanu.

= 2. Efekty działania aplikacji

== 2.1. Widok zbiorczej listy zadań
Zrzut ekranu prezentujący `MainActivity` ze zbiorem zadań opatrzonych datą oraz odpowiednim symbolem statusu.

#figure(
  image("zbiorcze.jpg", width: 65%),
  caption: [Widok zbiorczej listy zadań]
)

== 2.2. Widok pojedynczego zadania ze szczegółami (niewykonane)
Zrzut ekranu po wybraniu zadania z listy. Aktywność `DetailActivity` wyświetla pełne dane i aktywne przyciski sterujące, przy czym obecny status to „niewykonane”.

#figure(
  image("niewykonane.jpg", width: 65%),
  caption: [Szczegóły zadania - status niewykonane]
)

== 2.3. Zmiana statusu na wykonane
Stan po naciśnięciu przycisku zmiany statusu. Interfejs graficzny w `DetailActivity` (zielone koło) dokumentuje przejście zadania w stan „wykonane”.

#figure(
  image("wykonane.jpg", width: 65%),
  caption: [Szczegóły zadania - status wykonane]
)

== 2.4. Widok zadania przeterminowanego
Gdy termin minie, zadanie automatycznie przechodzi w stan „przeterminowane”. Poniższy zrzut ilustruje ten stan w oknie głównym, uniemożliwiający dalszą interakcję w szczegółach.

#figure(
  image("przeterminowane.jpg", width: 65%),
  caption: [Zadanie przeterminowane (lista zbiorcza)]
)
