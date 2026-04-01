= Opis funkcjonalności interfejsu

Aplikacja implementuje zarządzanie zadaniami ze zdefiniowanymi stanami oraz poziomami trudności. Interfejs dzieli się na sekcję wprowadzania danych oraz dynamiczną listę rekordów.

#figure(
  image("Caly_Panel_Ze_Wszystkim.png", width: 90%),
  caption: [Główny panel aplikacji "Lista Zadań do Wykonania"]
)

== Moduł wprowadzania danych
Górny panel zawiera formularz tworzenia nowego zadania. Składa się z następujących elementów:
- Pole wprowadzania tytułu zadania.
- Pole wprowadzania szczegółów/opisu.
- Selektor terminu wykonania (data i godzina).
- Inicjalne pole numeryczne ustalające stopień trudności.
- Przycisk wyzwalający akcję dodania rekordu do listy.

== Reprezentacja zadań
Każdy element listy renderowany jest w postaci niezależnego wiersza zawierającego:
- Tytuł i szczegóły zadania.
- Zadeklarowany termin wykonania.
- Aktualny status wyznaczający dostępne akcje.
- Wskaźnik trudności (wartość numeryczna w skali 0-10 oraz wizualizacja za pomocą gwiazdek).
- Kolorowane obramowanie boczne identyfikujące bieżący stan (np. zielone - wykonane, niebieskie - oczekujące, różowe - przeterminowane).

== Zarządzanie statusem i akcje warunkowe
System wymusza logikę biznesową opartą na trzech głównych statusach:

- *Status: Oczekujące*
  Zadanie w trakcie realizacji. Interfejs udostępnia kontrolki `+` i `-` do kalibracji poziomu trudności. Aktywny jest przycisk zmiany stanu na wykonane. Brak operacji usunięcia zadania.

- *Status: Wykonane*
  Zadanie zakończone. Mechanizm modyfikacji trudności zostaje zablokowany. Dostępne operacje to rewersja statusu ("Zmień na niewykonane") oraz trwała destrukcja rekordu ("Usuń").

- *Status: Przeterminowane*
  Czas systemowy przekroczył zdefiniowany termin wykonania. Modyfikacja trudności jest zablokowana. Użytkownik zachowuje możliwość oznaczenia zadania jako wykonane lub jego usunięcia z systemu.
