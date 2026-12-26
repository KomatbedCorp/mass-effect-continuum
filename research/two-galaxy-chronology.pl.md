# Mass Effect — wspólna chronologia Drogi Mlecznej i Andromedy

**Wstępny audyt, 24 grudnia 2026. Spoilery. Nie ustalamy jeszcze daty Continuum ani historii przyszłości.**  
[Pełna analiza EN](two-galaxy-chronology.md) · [Źródła](../data/sources.json) · [Twierdzenia](../data/claims.json) · [Proponowane zdarzenia](chronology-events.proposed.json)

| Okres | Droga Mleczna | Andromeda |
|---|---|---|
| Starożytność | Katastrofa Tuchanki ok. 1900 p.n.e., początki Rady | Kodeks datuje stworzenie angarów na ok. 1600 p.n.e. |
| 80 n.e. i później | Uplift krogan, wojny z rachni, rebelie i genofagium | Niezależny rozwój Heleus |
| Około 3 stulecia przed trylogią | Historyczna wojna quarian z gethami | Brak wspólnej historii |
| 2148–2165 | Mars, Charon, Przymierze, Wojna Pierwszego Kontaktu, ambasada | Brak udokumentowanego kontaktu |
| 2172–2186 | Inicjatywa, trylogia, wojna ze Żniwiarzami | Pierwsza fala Inicjatywy wylatuje w 2185 r. |
| Ok. 2400 n.e. według kodeksu | Nieznana przyszłość zależna od zakończenia | Plaga, upadek i odbudowa angarów |
| Około 70–75 lat przed 2819 | Brak ustalonej historii | Kettowie przybywają do Heleus |
| 2818–2819 | Nieznana sytuacja | Stopniowe przybycie pierwszej fali według poradnika; Hyperion w 2819 |
| Po MEA | Brak potwierdzonego wspólnego stanu świata | Meridian, nierozwiązane zagadki i ostrzeżenie z arki |

Kodeks i poradnik Prima różnią się w datowaniu starożytnej historii Heleus oraz Plagi. Poradnik wskazuje zakres 2450–2600, kodeks około 2400 n.e. Zapisaliśmy rozbieżności zamiast wymyślać kompromis. Pełne powieści *Nexus Uprising* i *Annihilation* wymagają audytu. Kryzys arki opisany około 30 lat przed celem nie daje podstaw do przyjęcia roku 2789.

## Najważniejsze ograniczenia technologiczne

2819 − 2185 = 634 lata; 2819 − 2186 = 633 lata. To różnice lat kalendarzowych, nie dokładny czas wszystkich podróży ani wiek pasażerów. Kriostaza nie zatrzymuje czasu poza statkiem.

- QEC w fikcyjnym świecie Mass Effect umożliwia błyskawiczną komunikację między sparowanymi urządzeniami na dużą odległość. Nie gwarantuje obecności działającego odbiornika w Drodze Mlecznej i nie transportuje materii.
- Przekaźniki, FTL, sieci boi komunikacyjnych oraz obserwacje gethów to odmienne mechanizmy. Nie wolno ich utożsamiać.
- Każde proponowane połączenie galaktyk wymaga określenia nadawcy, odbiorcy, daty, technologii, przepustowości, opóźnienia oraz możliwości awarii. Podróż statkiem wymaga osobnego uzasadnienia logistycznego.
- Ponad sześć stuleci między trylogią i otwarciem MEA nie wyznacza automatycznie daty Continuum ani nie wymazuje konsekwencji ME3.

## Organizacja pracy

24 zdarzenia są w osobnym pliku kandydackim, ponieważ PR #3 edytuje główną oś czasu, a PR #7 zawiera część wymaganych twierdzeń. Nie nadpisujemy poprzedniej pracy. Po zaakceptowaniu podstawy przeniesiemy rekordy do data/timeline.json. Walidator nie obsługuje dat p.n.e. jako liczb ujemnych, więc przechowujemy je jawnie w opisie, nie zmieniamy na daty n.e. Zwykłe CI nie analizuje pliku kandydackiego przed integracją.

Następny etap: rejestry postaci i frakcji, następstwa rozwoju cywilizacyjnego, weryfikacja gier i powieści oraz decyzja o modelu fanowskiej ciągłości. Żaden przyszły konflikt, los postaci lub termin sequela nie został zatwierdzony.
