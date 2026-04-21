#set page(paper: "a4", margin: 1.5cm)
#set text(font: "Linux Libertine", size: 12pt)

#align(center)[
  #text(size: 16pt, weight: "bold")[Sprawozdanie - Laboratorium 3]
  #v(1em)
  [Szymon Boniuk], Nr albumu: [337314]
]

#v(2em)

= 1. Opis modelu danych
Model relacyjny składa się z pięciu tabel:
- *nauczyciele*: Przechowuje informacje personalne. Relacja 1:N do tabel `kalendarz_nauczycieli` oraz `lekcje`.
- *studenci*: Przechowuje dane kursantów. Relacja 1:N do tabeli `lekcje`.
- *lista_przedmiotow*: Słownik dostępnych kursów. Relacja 1:N do tabeli `lekcje`.
- *kalendarz_nauczycieli*: Definiuje dostępność czasową. Klucz obcy wskazuje na tabelę `nauczyciele`.
- *lekcje*: Centralna tabela asocjacyjna realizująca relację N:M między nauczycielami, studentami i przedmiotami w konkretnym wymiarze czasu.

= 2. Dane wypełniające poszczególne tabele

#image("naucz.png")
#v(100pt)

#image("stud.png")
#v(100pt)

#image("lista_przed.png")
#v(100pt)

#image("kal_naucz.png")
#v(100pt)

#image("lekcje.png")
#v(100pt)

= 3. Wyniki wywołań funkcji F1 - F7
#raw(
"--- F1: Liczba studentów z lekcjami w dni powszednie ---
Wynik: 2

--- F2: Liczba nauczycieli z lekcjami w weekendy ---
Wynik: 1

--- F3: Student z największą liczbą lekcji ---
Wynik: 1, Kamil A, s1@x.com

--- F4: Najczęściej umawiany przedmiot ---
Wynik: matematyka (liczba lekcji: 7)

--- F5: Liczba lekcji z matematyki ---
Wynik: 7

--- F6: Liczba lekcji w środę ---
Wynik: 3

--- F7: Lekcje wybranego nauczyciela w podanym dniu ---
Lista:
 Lekcja ID: 1, Student ID: 1, Przedmiot ID: 1
 Lekcja ID: 2, Student ID: 2, Przedmiot ID: 1
 Lekcja ID: 3, Student ID: 1, Przedmiot ID: 1
Wynik (suma): 3", block: true
)
