# ADR-0002 — Historia wyjściowa każdej wersji „Continuum”

[English](0002-version-world-states.md)

Status: propozycja (proposed)
Data: 2026-12-24
Właściciel decyzji: @Komatbed
Powiązane: opiera się na [ADR-0001](0001-me3-ending-model.pl.md); dowody w [PR 7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) i [PR 9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), oba niescalone
Zastępuje: nic

**Spoilery z trylogii. To założenie robocze: opiekun projektu wybrał osobne wersje, ale nie zatwierdził jeszcze zakresu ani poniższych wyników.**

## Pytanie i ograniczenia

ADR-0001 proponuje jedną ustaloną historię na wersję. Jakie wyniki Rannoch i genofagium oraz jaki los Sheparda ma odziedziczyć każda z nich? Kombinacja musi być możliwa w grach i służyć pytaniu, które stawia dana wersja.

## Dowody i identyfikatory

Wszystkie twierdzenia mają status `proposed` i czekają na sprawdzenie w grach.

- Rannoch: CLM-ME3-RANNOCH-PEACE, CLM-ME3-RANNOCH-PEACE-PREREQ, CLM-ME3-RANNOCH-GETH, CLM-ME3-LEGION-PEACE, CLM-ME3-TALI-GETH.
- Genofagium: CLM-ME3-GENOPHAGE-CURE, CLM-ME3-GENOPHAGE-SABOTAGE, CLM-ME3-MORDIN-CURE, CLM-ME3-MORDIN-PERSUADE.
- Zakończenia: CLM-ME3-DESTROY-SYNTHETICS, CLM-ME3-DESTROY-DEATH, CLM-ME3-CONTROL, CLM-ME3-SYNTHESIS.
- Epoka: CLM-CHRONO-MEA-2819.

## Możliwości

1. **Wszędzie te same wyniki Rannoch i genofagium.** Łatwo porównać wersje, ale miałyby te same główne rany i byłyby do siebie podobne.
2. **Jedna celowo wybrana rana na wersję.** Każda dziedziczy stratę, która wyostrza jej własne pytanie.
3. **Brak decyzji.** Zarysy opierałyby się na niewypowiedzianych założeniach.

## Rekomendacja

**Niczego nie zatwierdzono. Rekomendacja: możliwość 2.**

| Wymiar | Zniszczenie | Kontrola | Synteza |
|---|---|---|---|
| `me3_ending` | `destroy` | `control` | `synthesis` |
| `rannoch` | `peace` (pokój) | `peace` (pokój) | `geth` (zwycięstwo gethów) |
| `genophage` | `cured` (wyleczone) | `sabotaged` (sabotaż) | `cured` (wyleczone) |
| `tuchanka_leader` | `wrex` | `wreav` | `wrex` |
| `eve_fate` | `alive` (żyje) | `dead` (nie żyje) | `alive` (żyje) |
| `mordin_at_tuchanka` | `present`, ginie | `present`, przeżywa Tuchankę | `present`, ginie |
| `mordin_sabotage` | `not_applicable` | `persuaded` (przekonany) | `not_applicable` |
| `tali_at_rannoch` | `present` | `present` | `present`, ginie |
| `legion_at_rannoch` | `present`, poświęca się | `present`, poświęca się | `present` |
| `shepard_fate` | `dead` | `dead` | `dead` |
| **Rana** | Gethy zawarły pokój, a potem zginęły przez zwycięstwo. | Lek był kłamstwem, a pamięć strażnika może kryć prawdę. | Wędrowna Flota zginęła przed zmianą, która miała zakończyć takie wojny. |

**Dlaczego Shepard nie żyje we wszystkich trzech.** Kontrola i Synteza tego wymagają. W Zniszczeniu to wybór: scena oddechu nie staje się obietnicą, a historia należy do nowych bohaterów. Inteligencja w Kontroli jest osobną postacią, a nie ocalałym Shepardem.

**Epoka.** Wszystkie wersje dzieją się po wydarzeniach *Mass Effect: Andromeda*, czyli ponad 633 lata po wojnie. Dzięki temu „The Last Ark” może być pierwsza. Dokładnego roku nie proponuję. Wybór wynika z tego, że Andromeda zaczyna się w 2819 roku, a nie z doniesień o planach anulowanej gry.

## Skutki dla stanu świata

- Wynik „wygrywają quarianie, gethy zniszczone” nie występuje w żadnej wersji. Może zastąpić inny, jeśli opiekun chce go pokazać.
- Tylko Kontrola ma żywą cywilizację gethów obok potomków Wędrownej Floty.
- Wymiary spoza tabeli, w tym Rada, raknii i baza Zbieraczy, pozostają `unknown` i nie wolno ich używać po cichu.
- Decyzje Rydera pozostają otwarte. Tylko zarys Syntezy zależy od kontaktu z Andromedą.

## Zmiany w projekcie

Dane się nie zmieniają. Z tabeli korzystają [zarysy fabuły](../story/outlines.pl.md). Dobroczyńca pozostaje niezidentyfikowany.

## Dalsze kroki i otwarte pytania

1. Opiekun projektu potwierdza lub zmienia każdą kolumnę.
2. Trzeba sprawdzić w grach, czy każda pełna kombinacja może wystąpić, zwłaszcza pokój na Rannoch razem z wariantem Zniszczenia, w którym Shepard ginie, oraz warunki przeżycia Eve.
3. Zanim pojawi się żyjący świadek wojny, potrzebne są źródła o długości życia asari i krogan.
4. Po zatwierdzeniu do plików danych trafią zapisy warunkowe.

## Zatwierdzenie przez człowieka

Oczekuje. Uzupełnia opiekun projektu.
