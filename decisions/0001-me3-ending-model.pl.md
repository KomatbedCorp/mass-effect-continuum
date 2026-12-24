# ADR-0001 — Jak „Continuum” traktuje zakończenia Mass Effect 3

[English](0001-me3-ending-model.md)

Status: propozycja (proposed)
Data: 2026-12-24
Właściciel decyzji: @Komatbed
Powiązane PR-y: dowody w [PR 5](https://github.com/KomatbedCorp/mass-effect-continuum/pull/5), [PR 7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) i [PR 9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), wszystkie jeszcze niescalone
Zastępuje: nic

**Spoilery z całej trylogii. To rekomendacja, a nie zatwierdzony wybór.**

## Pytanie i ograniczenia

Cztery zakończenia zostawiają cztery różne galaktyki. Zanim „Continuum” dostanie epokę, układ sił i obsadę, trzeba ustalić, którą z nich opisuje tekst. To dwa osobne pytania:

1. **Model:** czy historia obejmuje kilka zakończeń, jedno, czy wspólną przyszłość, do której prowadzi kilka zakończeń?
2. **Gałąź:** jeśli jedno zakończenie, to które?

Ograniczenia wynikają z [konstytucji](../governance/constitution.md): wybory muszą mieć znaczenie i żadnego zakończenia nie wolno skasować ukrytym retconem (zasada 2), nie ma wszechmocnych spisków (5), przeskok o stulecia wymaga wiarygodnej historii (6), a opowieść musi mieć prawdziwy finał (9). „Continuum” to proza: czytelnik dostaje jeden tekst i nie zaimportuje zapisu gry.

## Dowody i identyfikatory

Poniższe identyfikatory są w otwartych PR-ach, a nie na main. Wszystkie mają status `proposed` i opierają się na transkrypcjach, poradnikach lub doniesieniach prasy, a nie na ponownym przejściu gry.

| Ustalenie | Identyfikatory |
|---|---|
| Zniszczenie usuwa Żniwiarzy, ale też EDI i gethy, które przetrwały Rannoch. Shepard w części wariantów ginie, a w jednym widać oddech. | K: CLM-ME3-DESTROY-REAPERS, CLM-ME3-DESTROY-SYNTHETICS, CLM-ME3-DESTROY-DEATH, CLM-ME3-DESTROY-BREATH |
| Kontrola kosztuje biologiczne życie Sheparda. Ocalałymi Żniwiarzami kieruje inteligencja wywodząca się z Sheparda, a oni pomagają w odbudowie. | K: CLM-ME3-CONTROL, CLM-ME3-CONTROL-REBUILD |
| Synteza kosztuje życie Sheparda i zmienia życie organiczne oraz syntetyczne. Ocaleli Żniwiarze pomagają w odbudowie. | K: CLM-ME3-SYNTHESIS, CLM-ME3-SYNTHESIS-REAPERS |
| Po Odmowie żniwa trwają. Z archiwum Liary korzysta dopiero późniejsza cywilizacja. | K: CLM-ME3-REFUSAL, CLM-ME3-REFUSAL-ARCHIVE |
| Anulowana gra miała podobno uznawać różne zakończenia i zacierać różnice przez stulecia; inna relacja mówi o różnych liniach czasu. Tych relacji nie uzgodniono. | R: CLM-UNIVERSE-ENDINGS-RUMOR; T: CLM-UNIVERSE-CHOICE-TIMELINES, CLM-VALENTE-ENDINGS-WORK |

Plany anulowanej gry są kontekstem, a nie powodem wyboru modelu.

## Możliwości

### Model A: osobna historia dla każdego zakończenia

„Continuum” istnieje w równoległych wersjach, po jednej na każde obsługiwane zakończenie.

- **Za:** najwierniejszy wyborom graczy. Niczego nie uśrednia.
- **Przeciw:** najwięcej pracy. W jednej wersji Żniwiarzy nie ma, w dwóch działają, więc zmieniają się układ sił, możliwości przeciwnika i finał. To osobne fabuły, a nie warianty scen. Trzy zakończenia, trzy wyniki Rannoch i dwa wyniki genofagium dają już 18 kombinacji, bez losów postaci.
- **Główne ryzyko:** żadna wersja nie zostanie ukończona.

### Model B: jedna jawnie wybrana gałąź

Tekst idzie za jednym zakończeniem i na początku otwarcie mówi, że to fanowska ciągłość tego projektu. Pozostałe zakończenia są nadal ważne i nie stają się pomyłką, snem ani symulacją.

- **Za:** konsekwencje mogą być konkretne, a strata zachowuje ciężar. Jedną historię da się sprawdzić i skończyć.
- **Przeciw:** kto wybrał inaczej, nie zobaczy swojej galaktyki. Wybór wywoła spory.
- **Główne ryzyko:** gałąź zostanie odebrana jako wskazanie „słusznego” zakończenia. Jawna nota i szacunek w tekście zmniejszą to ryzyko, ale go nie usuną.

### Model C: wspólna przyszłość po różnych historiach

Różne zakończenia po stuleciach prowadzą do z grubsza tej samej teraźniejszości.

- **Za:** najszersze grono odbiorców i jedna główna fabuła.
- **Przeciw:** trzeba wyjaśnić, dlaczego Żniwiarze przestają się liczyć po Kontroli i Syntezie, jak życie syntetyczne odzyskuje dużą rolę po Zniszczeniu i co stało się z samą Syntezą. Każde wyjaśnienie wymaga osobnej historii. W prozie pozostałe różnice albo trafią na kartki, co prowadzi z powrotem do modelu A, albo zostaną mgliste.
- **Główne ryzyko:** ukryty retcon, którego zakazuje zasada 2, z upływem czasu w roli resetu.

### Brak decyzji

Research może trwać, ale epoka, frakcje, późniejsze życie Liary i rola gethów pozostają zablokowane. Sceny pisane teraz mogą wymagać przepisania.

### Porównanie

To ocena redakcyjna, a nie pomiar.

| Kryterium | A: osobne | B: jedna gałąź | C: wspólna przyszłość |
|---|---|---|---|
| Konkretne konsekwencje | Mocna strona | Mocna strona | Słaba strona |
| Uwzględnia różne zakończenia graczy | Mocna strona | Słaba strona | Średnio |
| Praca nad ciągłością | Bardzo duża | Najmniejsza | Duża |
| Szansa na ukończenie | Mała | Duża | Średnia |
| Ryzyko złamania zasady 2 | Małe | Małe, jeśli wybór jest jawny | Duże |

## Rekomendacja

**Niczego jeszcze nie wybrano. Rekomendacja: model B i Zniszczenie jako gałąź.**

Model B najlepiej pasuje do ukończonego utworu literackiego. Za skupienie płaci otwarcie, pomijając galaktyki części graczy. Model C ten koszt ukrywa, a model A go mnoży.

Gałąź to osobny wybór:

| Gałąź | Co daje historii | Ile kosztuje |
|---|---|---|
| **Zniszczenie** (rekomendowane) | Żniwiarze nie rozstrzygną żadnego konfliktu, więc muszą to zrobić ludzie, inne gatunki i instytucje. Wyraźna wina i żałoba po EDI i gethach. | Nie ma EDI ani ocalałych gethów. Potęga gethów, ważna w materiałach N7 i przeciekach, nie może po prostu wrócić. |
| Kontrola | Mocne pytanie o władzę i jej prawomocność pod okiem strażnika wywodzącego się z Sheparda. | Obecność strażnika trzeba tłumaczyć w każdym kryzysie, a dziedzictwo Sheparda może przyćmić nowego bohatera (zasada 1). |
| Synteza | Najbardziej niezwykłe społeczeństwo oraz pytania o zgodę i tożsamość. | W każdej scenie trzeba definiować odmienione życie, a opublikowanych szczegółów jest mało. |
| Odmowa | Tragiczna, odległa opowieść o dziedzictwie. | Nic nie potwierdza, że cywilizacje tego cyklu przetrwały, więc byłby to inny projekt. |

**Najmocniejszy kontrargument:** Zniszczenie usuwa gethy, jeden z najlepszych wątków serii. Jeśli cywilizacja gethów jest w Twoim „Continuum” niezbędna, wybierz Kontrolę lub Syntezę. Po Zniszczeniu każdy późniejszy lud syntetyczny musi być nowy i mieć własną historię, a nie być kopią zapasową Legiona, EDI czy utraconych gethów.

**„The Last Ark” może pozostać neutralna.** Nie można zakładać, że pasażerowie arki quarian i Ryder wiedzą, jak skończyła się wojna. Opowieść nie musi wskazywać zakończenia, dopóki nie nawiąże kontaktu z Drogą Mleczną. Można więc nad nią pracować niezależnie od wybranego modelu.

## Skutki dla stanu świata

Jeśli rekomendacja zostanie przyjęta:

- **`me3_ending`:** zapisy „Continuum” używają wartości `destroy`. Zapisy o innych zakończeniach zostają, bo opisują gry.
- **`rannoch`:** nadal otwarte. Po pokoju strata gethów boli najbardziej; zwycięstwo gethów oznacza, że zniszczona została także Wędrowna Flota. Potrzebna osobna decyzja.
- **`genophage` i przywództwo na Tuchance:** nadal otwarte. Krogańska wojna domowa pasuje do obu wyników, ale z innych przyczyn.
- **`shepard_fate`:** nadal otwarte. Scena oddechu nie dowodzi powrotu do zdrowia. W historii osadzonej stulecia później Shepard powinien być dziedzictwem, a nie gościnnym występem.
- **Przekaźniki:** uszkodzone w różnym stopniu. Odbudowa bez Żniwiarzy wymaga czasu, zasobów i ma cenę polityczną.
- **Andromeda:** nie zakładamy tam żadnego działania Tygla. Decyzje Rydera pozostają otwarte.

## Zmiany w projekcie

- Ta propozycja nie zmienia danych. Nie zatwierdza żadnego wydarzenia, postaci ani tajemnicy.
- Tożsamość Dobroczyńcy (MYS-BENEFACTOR) pozostaje otwarta.
- Po przyjęciu decyzji `story/README.md` i oba pliki README powinny podać model bez dużych spoilerów.

## Dalsze kroki i otwarte pytania

1. Opiekun projektu wybiera model, a przy modelu B także gałąź.
2. PR-y 5, 7 i 9 przechodzą recenzję, żeby cytowane dowody były na main, zanim ta decyzja dostanie status `accepted`.
3. Osobno zapadają decyzje o Rannoch, genofagium i epoce.
4. Późniejsza zmiana modelu wymaga nowej decyzji zastępującej tę.

Otwarte pozostaje, czy krótkie teksty towarzyszące mają pokazać inne zakończenia i jak daleko poza znane ofiary sięgnęły zniszczenia życia syntetycznego.

## Zatwierdzenie przez człowieka

Oczekuje. Uzupełnia opiekun projektu.
