# ADR-0001 — Jak „Continuum” traktuje zakończenia Mass Effect 3

[English](0001-me3-ending-model.md)

Status: propozycja (proposed)
Data: 2026-12-24
Właściciel decyzji: @Komatbed
Powiązane PR-y: dowody w [PR 5](https://github.com/KomatbedCorp/mass-effect-continuum/pull/5), [PR 7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) i [PR 9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), wszystkie jeszcze niescalone
Zastępuje: nic

**Spoilery z całej trylogii.** Opiekun projektu wybrał model A 24 grudnia 2026. Dokument zachowuje status `proposed`, dopóki ten PR nie przejdzie recenzji, a cytowane dowody nie trafią na main.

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

## Wybrana możliwość i uzasadnienie

**Wybór opiekuna projektu: model A, osobna historia dla każdego zakończenia.**

Szkic rekomendował model B ze Zniszczeniem, głównie dlatego, że jedną historię łatwiej ukończyć. Opiekun wybrał model, który nie pomija żadnego z obsługiwanych zakończeń i nie zaciera różnic między nimi. Koszt jest znany: kilka fabuł zamiast jednej. Poniższy zakres to propozycja, jak nad tym kosztem zapanować. **Nie jest jeszcze zatwierdzony.**

### Proponowany zakres

1. **Trzy wersje:** Zniszczenie, Kontrola i Synteza. Każda ma własne przyczyny, główny konflikt i pełny finał. Żadna nie jest przedstawiana jako prawdziwa.
2. **Odmowa pozostaje poza tą trójką.** Nic nie potwierdza, że cywilizacje tego cyklu przetrwały, więc mogłaby najwyżej stać się osobnym krótkim tekstem o późniejszym cyklu.
3. **Jedna ustalona historia na wersję.** Każda wersja ma jeden wynik Rannoch, jeden wynik genofagium i jeden los Sheparda. Dzięki temu pilnujemy trzech historii zamiast 18 kombinacji. Konkretne wyniki wymagają osobnej decyzji.
4. **Wspólne pytania, a nie wspólne wydarzenia.** Wszystkie wersje pytają, kto ma prawo pilnować pokoju i za jaką cenę. Wydarzenie może się powtórzyć tylko wtedy, gdy w każdej wersji ma własną przyczynę.
5. **Jedna wersja naraz.** Najpierw krótkie zarysy wszystkich trzech, potem ukończenie jednej przed rozpoczęciem następnej. Dzięki temu szybko powstanie jedna pełna opowieść.

### Czym różnią się wersje

To punkty wyjścia do rozmowy (F), a nie zatwierdzone fabuły.

| Wersja | Sytuacja odziedziczona po zakończeniu | Pytanie, które może postawić historia |
|---|---|---|
| **Zniszczenie** | Nie ma Żniwiarzy, ale też EDI ani ocalałych gethów. Odbudowa zależy od tych, którzy przeżyli. | Kto odpowiada za zwycięstwo opłacone życiem sojuszników? |
| **Kontrola** | Żniwiarze pozostają, a kieruje nimi inteligencja wywodząca się z Sheparda. | Czy pokój jest prawowity, jeśli nikt nie może odmówić jego strażnikowi? |
| **Synteza** | Życie organiczne i syntetyczne zostało zmienione. Żniwiarze pozostają jako pomocnicy. | Co jesteśmy sobie winni po zmianie, na którą nikt się nie zgodził? |

### Wynikające z tego zasady

- Każdy późniejszy lud syntetyczny w wersji ze Zniszczeniem musi być nowy, a nie być kopią zapasową Legiona, EDI czy utraconych gethów.
- Strażnik w Kontroli musi mieć określone cele i ograniczenia, inaczej rozstrzygnie każdy konflikt (konstytucja, zasada 5).
- Przed napisaniem pierwszej sceny Syntezy trzeba uzgodnić, co dokładnie się zmieniło.
- Każda przyszła scena, wydarzenie i stan postaci ma warunek `me3_ending`, chyba że obowiązuje we wszystkich trzech wersjach.

**„The Last Ark” może pozostać jedną opowieścią.** Nie można zakładać, że pasażerowie arki quarian i Ryder wiedzą, jak skończyła się wojna. Jeden tekst może poprzedzać wszystkie trzy wersje, dopóki nie nawiązuje kontaktu z Drogą Mleczną.

## Skutki dla stanu świata

- **`me3_ending`:** zapisy „Continuum” używają wartości `destroy`, `control` lub `synthesis`. Zapisy o `refusal` zostają, bo opisują gry.
- **`rannoch`:** jeden wynik na wersję, nadal otwarte. Niezależnie od wyboru ocalałe gethy giną w Zniszczeniu.
- **`genophage` i przywództwo na Tuchance:** jeden wynik na wersję, nadal otwarte.
- **`shepard_fate`:** w Kontroli i Syntezie biologiczne życie Sheparda się kończy. W Zniszczeniu sprawa jest otwarta; scena oddechu nie dowodzi powrotu do zdrowia.
- **Przekaźniki:** w Kontroli i Syntezie Żniwiarze mogą pomóc w odbudowie. W Zniszczeniu potrzeba innych zasobów i prawdopodobnie więcej czasu.
- **Andromeda:** nie zakładamy tam żadnego działania Tygla. Decyzje Rydera pozostają otwarte.

## Zmiany w projekcie

- Ta propozycja nie zmienia danych. Nie zatwierdza żadnego wydarzenia, postaci ani tajemnicy.
- Tożsamość Dobroczyńcy (MYS-BENEFACTOR) pozostaje otwarta.
- Po przyjęciu decyzji `story/README.md` i oba pliki README powinny bez dużych spoilerów informować, że „Continuum” ma osobne wersje dla różnych zakończeń.

## Dalsze kroki i otwarte pytania

1. Opiekun projektu potwierdza lub zmienia proponowany zakres, w tym miejsce Odmowy.
2. PR-y 5, 7 i 9 przechodzą recenzję, żeby cytowane dowody były na main, zanim ta decyzja dostanie status `accepted`.
3. Kolejna decyzja ustala wyniki Rannoch i genofagium, los Sheparda w każdej wersji oraz epokę. Propozycja jest w [ADR-0002](0002-version-world-states.pl.md).
4. Opiekun projektu ocenia [proponowane zarysy](../story/outlines.pl.md), a potem następuje wybór tej, która zostanie napisana jako pierwsza.
5. Późniejsza zmiana modelu wymaga nowej decyzji zastępującej tę.

Otwarte pozostaje, czy wszystkie wersje mają wspólną epokę i bohatera oraz jak daleko poza znane ofiary sięgnęły zniszczenia życia syntetycznego.

## Zatwierdzenie przez człowieka

Opiekun projektu wybrał model 24 grudnia 2026. Zatwierdzenie proponowanego zakresu i tego PR-a jeszcze oczekuje.
