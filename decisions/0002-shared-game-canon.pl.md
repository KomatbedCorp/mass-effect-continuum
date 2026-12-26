# ADR-0002 — Jeden wspólny kanon decyzji z gier

[English](0002-shared-game-canon.md) · [Pełna lista decyzji](0002-lista-decyzji.pl.md) · [Dane](../data/shared-canon.json)

Status: propozycja (proposed)
Data: 2026-12-24
Właściciel decyzji: @Komatbed
Powiązane: opiera się na [ADR-0001](0001-me3-ending-model.pl.md); dowody w [PR 7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) i [PR 9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9)
Zastępuje: wcześniejszy, nigdy niescalony szkic tej decyzji, w którym każda wersja miała własne wyniki Rannoch i genofagium

**Spoilery z całej serii.** Opiekun projektu wybrał jedną wspólną historię 24 grudnia 2026 i wypełnił formularz obejmujący 127 decyzji. Dokument zachowuje status `proposed` do zatwierdzenia redakcyjnego.

## Pytanie i ograniczenia

Jakie decyzje z gier stoją za „Continuum”? Opiekun postanowił, że będą wspólne dla wszystkich wersji. Różni je tylko finał ME3. Cały zestaw musi być możliwy w jednym przejściu każdej gry.

## Dowody i identyfikatory

- Wybór jednego zestawu to decyzja fanowska (F). Nie opisuje oficjalnego kanonu.
- Wyniki w grach: CLM-ME3-RANNOCH-PEACE, CLM-ME3-RANNOCH-PEACE-PREREQ, CLM-ME3-LEGION-PEACE, CLM-ME3-GENOPHAGE-CURE, CLM-ME3-MORDIN-CURE, CLM-ME3-MAELON-DATA, CLM-ME3-RACHNI-QUEEN, CLM-ME3-DESTROY-BREATH.
- Epoka: CLM-CHRONO-MEA-2819.
- Wiele mniejszych decyzji nie ma jeszcze wpisu w rejestrze źródeł.

## Możliwości

1. **Osobna historia dla każdej wersji.** Mocniejsze kontrasty, ale trzy historie do pilnowania. Tak było w poprzednim szkicu.
2. **Jedna wspólna historia.** Wszystkie różnice między wersjami wynikają tylko z finału.
3. **Brak decyzji.** Zarysy opierałyby się na niewypowiedzianych założeniach.

## Wybrana możliwość i uzasadnienie

**Wybór opiekuna projektu: możliwość 2.** Ciągłość łatwiej utrzymać, a finał jest jedyną zmienną, więc wersje da się uczciwie porównać.

| Obszar | Wspólny kanon |
|---|---|
| Shepard | John Shepard z Ziemi, bohater wojenny, inżynier, raczej Idealista. Przez całą trylogię związany z Ashley Williams. |
| Mass Effect 1 | Virmire przeżywają Ashley, Wrex i Kirrahe. Królowa raknii jest wolna. Rada ocalona. Radnym zostaje Anderson. |
| Mass Effect 2 | Przeżywa cała drużyna i załoga, wszyscy lojalni. Baza Zbieraczy zniszczona. Dane Maelona zachowane. Heretycy gethów przeprogramowani. Tali uniewinniona, a wina jej ojca zatajona. |
| Mass Effect 3 | Genofagium wyleczone, Mordin oddaje za to życie. Quarianie i gethy zawierają pokój, a Legion się poświęca. Raknii znów uratowane. Do wojny dołączają Javik, Lewiatan i Omega Arii. EDI jest z Jokerem, a Garrus z Tali. |
| Shepard po Zniszczeniu | Przeżywa wojnę i dożywa swoich dni. W Kontroli i Syntezie życie odbiera mu sam finał. |
| Andromeda | Pionierem jest Scott Ryder, związany z Peebee. Pionierami są też Raeka, Vederia i Avitus. Kadarą rządzi Sloane. Rdzeń mają kroganie. Heleusa reprezentuje Moshae Sjefa. Dunn przeżywa. Odzyskano wszystkie wspomnienia Aleca. |

### Umiejętności Sheparda

Opiekun wyobraża sobie Sheparda jako połączenie inżyniera, adepta i żołnierza: karabin szturmowy, strzał obalający, rzut, spalanie i amunicja zapalająca. Gry nie pozwalają na taki zestaw. Dotyczy on opisu Sheparda w opowieściach, a w danych klasą pozostaje inżynier.

### Pytania zostawione Claude’owi

Formularz pozwalał wybrać „Zdecyduj za mnie”. Te 12 odpowiedzi zaproponował Claude, a opiekun projektu przyjął je 24 grudnia 2026:

- **Mass Effect 1:** Conrad Verner potraktowany życzliwie; major Kyle się poddaje; Toombs powstrzymany, a naukowiec aresztowany; Helena Blake rozwiązuje gang.
- **Mass Effect 3:** Zaeed przeżywa.
- **Andromeda:** SI z Voeld trafia do angarów; Akksul i Aroane oszczędzeni; dr Aden w rękach władz; formuła wraca do dr. Nakamoto; źródło wody na Elaaden dostaje Nexus; Gil zostaje ojcem.

Pasują do raczej idealistycznego tonu pozostałych odpowiedzi.

### Czy taki zestaw jest możliwy?

Formularz nie wykrył bezpośrednich sprzeczności. Dwie kwestie, których nie mógł rozstrzygnąć, wyjaśnił potem opiekun projektu:

- **Pokój po przeprogramowaniu heretyków.** Przeprogramowanie nie daje punktów do pokoju, a zniszczenie daje dwa ([TheGamer](https://www.thegamer.com/mass-effect-3-save-geth-quarians/)). Pokój zależy wtedy od tego, że Tali nie została wygnana, Koris ocalał, spór Tali z Legionem załagodzono i wykonano misję z myśliwcami gethów. Opiekun potwierdził, że Shepard zrobił wszystko, czego wymagał pokój, więc wszystkie cztery warunki należą do kanonu.
- **Shepard przeżywa Zniszczenie.** To zmiana względem pierwszej odpowiedzi w formularzu. Scena oddechu wymaga największych sił ([RPG Site](https://www.rpgsite.net/feature/11186-mass-effect-3-endings-guide-all-choices-military-strength-best-ending)), co zgadza się z odpowiedzią o gotowości. Shepard dożywa zwykłego ludzkiego wieku, więc w epoce „Continuum” już go nie ma. Sama scena pokazuje tylko oddech, więc jego dalsze życie jest twórczością fanowską (F).

**Epoka.** Bez zmian względem poprzedniego szkicu: wszystkie wersje dzieją się po *Mass Effect: Andromeda*, ponad 633 lata po wojnie, bez dokładnego roku. Opiekun projektu przyjął to 24 grudnia 2026.

## Skutki dla stanu świata

- **Zniszczenie:** pokój na Rannoch i związek EDI z Jokerem sprawiają, że strata życia syntetycznego boli bardziej. W tym finale gethy, także przeprogramowani heretycy, nadal giną. Shepard przeżywa i musi z tym żyć.
- **Kontrola i Synteza:** na Rannoch żyją razem gethy i quarianie, a kroganie pod wodzą Wrexa są wyleczeni. Konflikt musi wynikać z finału, a nie z niezagojonej rany wojennej.
- **Przeprogramowani heretycy:** Shepard już raz zmienił czyjeś umysły bez zgody. Najwięcej znaczy to w Syntezie.
- **Dobroczyńca:** Ryder wie, że taka osoba istnieje, ale nie wie, kto to jest.

## Zmiany w projekcie

- Dochodzi plik `data/shared-canon.json`. Testy sprawdzają unikalność identyfikatorów wyborów, zgodność wartości ze znanymi wymiarami stanu świata i los Sheparda w każdym zakończeniu. Nadal trzeba sprawdzić, czy cały zestaw jest możliwy w jednej rozgrywce.
- Trzeba było zmienić zarysy Kontroli i Syntezy. Zobacz [zarysy](../story/outlines.pl.md).
- Zapisy o innych wynikach zostają, bo opisują gry.

## Dalsze kroki i otwarte pytania

1. Powiązać decyzje z wymiarami stanu świata z PR #7 i objąć nowy plik kontrolą.
2. Zanim pojawi się żyjący świadek wojny, potrzebne są źródła o długości życia asari i krogan.

## Zatwierdzenie przez człowieka

Opiekun projektu podał decyzje 24 grudnia 2026. Tego samego dnia przyjął odpowiedzi zostawione Claude’owi, epokę i zwykłą długość życia Sheparda po Zniszczeniu. ADR czeka na formalne zatwierdzenie.
