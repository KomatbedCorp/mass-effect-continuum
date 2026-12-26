# ADR-0002 — One shared canon of game choices

[Polski](0002-shared-game-canon.pl.md) · [Full data](../data/shared-canon.json) · [Full list in Polish](0002-lista-decyzji.pl.md)

Status: proposed
Date: 2026-12-24
Owner: @Komatbed
Related issue / PR: builds on [ADR-0001](0001-me3-ending-model.md); evidence in [PR #7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) and [PR #9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9)
Supersedes: an earlier draft of this ADR, never merged, which gave each version its own Rannoch and genophage outcomes

**Spoilers for the whole series.** The maintainer chose one shared history on 2026-12-24 and answered a form covering 127 choices. The record stays `proposed` until editorial acceptance.

## Question and constraints

Which choices from the games lie behind Continuum? The maintainer decided that all versions share them. Only the Mass Effect 3 ending differs. The set must be possible within one playthrough of each game.

## Evidence and IDs (K/O/T/R/H/F)

- Choosing one set is a fan decision (F). It does not describe an official canon.
- Outcomes in the games: CLM-ME3-RANNOCH-PEACE, CLM-ME3-RANNOCH-PEACE-PREREQ, CLM-ME3-LEGION-PEACE, CLM-ME3-GENOPHAGE-CURE, CLM-ME3-MORDIN-CURE, CLM-ME3-MAELON-DATA, CLM-ME3-RACHNI-QUEEN, CLM-ME3-DESTROY-BREATH.
- Era: CLM-CHRONO-MEA-2819.
- Many smaller choices have no source record yet.

## Options (including doing nothing)

1. **A different history per version.** Sharper contrasts, but three histories to maintain. This was the earlier draft.
2. **One shared history.** Every difference between versions comes from the ending alone.
3. **Do nothing.** Outlines would rest on unstated assumptions.

## Chosen option and reasoning

**Chosen by the maintainer: option 2.** It keeps continuity work small and makes the ending the only variable, so the versions can be compared fairly.

| Area | Shared canon |
|---|---|
| Shepard | John Shepard, Earthborn, War Hero, Engineer, mostly Paragon. Partner throughout: Ashley Williams. |
| Mass Effect 1 | Ashley, Wrex and Kirrahe survive Virmire. The rachni queen is freed. The Council is saved. Anderson becomes councilor. |
| Mass Effect 2 | The whole squad and crew survive, all loyal. The Collector base is destroyed. Maelon's data is kept. The geth heretics are rewritten. Tali is cleared, with her father's guilt concealed. |
| Mass Effect 3 | The genophage is cured and Mordin dies for it. Quarians and geth make peace and Legion is sacrificed. The rachni are rescued again. Javik, Leviathan and Aria's Omega join the war. EDI and Joker are together, as are Garrus and Tali. |
| Shepard after Destroy | Survives the war and lives out his life. In Control and Synthesis the ending itself takes his life. |
| Andromeda | Scott Ryder is Pathfinder, with Peebee as partner. Raeka, Vederia and Avitus are Pathfinders. Sloane rules Kadara. The krogan hold the drive core. Moshae Sjefa represents Heleus. Dunn survives. All of Alec's memories are recovered. |

### Shepard's skills

The maintainer imagines Shepard as a mix of engineer, adept and soldier: an assault rifle, Concussive Shot, Throw, Incinerate and incendiary ammunition. The games do not allow this combination. It applies to how Shepard is described in the stories, while the class in the data stays Engineer.

### Questions the maintainer delegated

The form allowed "decide for me". These 12 answers were proposed by Claude, and the maintainer accepted them on 2026-12-24:

- **Mass Effect 1:** Conrad Verner treated kindly; Major Kyle surrenders; Toombs is stopped and the scientist arrested; Helena Blake disbands her gang.
- **Mass Effect 3:** Zaeed survives.
- **Andromeda:** the Voeld AI goes to the angara; Akksul and Aroane are spared; Dr Aden is held by the authorities; the formula returns to Dr Nakamoto; the Elaaden water source goes to the Nexus; Gil becomes a father.

They follow the mostly Paragon tone of the other answers.

### Is the combination possible?

The form found no direct conflicts. The maintainer then settled the two points it could not decide:

- **Peace after rewriting the heretics.** Rewriting gives no points towards peace, while destroying them gives two ([TheGamer](https://www.thegamer.com/mass-effect-3-save-geth-quarians/)). Peace then depends on Tali not being exiled, Koris being saved, the dispute between Tali and Legion being settled, and the fighter squadrons mission. The maintainer confirmed that Shepard did everything needed for peace, so all four are canon.
- **Shepard survives Destroy.** This changes the answer first given in the form. The breathing scene requires the largest forces ([RPG Site](https://www.rpgsite.net/feature/11186-mass-effect-3-endings-guide-all-choices-military-strength-best-ending)), which matches the answer about readiness. He lives a natural human lifespan, so he is no longer alive in the era of Continuum. The scene itself shows only a breath, so his later life is fan fiction (F).

**Era.** Unchanged from the earlier draft: all versions are set after *Mass Effect: Andromeda*, more than 633 years after the war, with no exact year. The maintainer accepted this on 2026-12-24.

## Consequences by world-state (ME3/MEA)

- **Destroy:** peace on Rannoch and EDI's relationship with Joker make the loss of synthetic life heavier. The geth, including the rewritten heretics, are still lost in this ending. Shepard survives and has to live with that.
- **Control and Synthesis:** geth and quarians both live on Rannoch, and the krogan are cured under Wrex. A conflict must come from the ending, not from an unhealed war wound.
- **Rewritten heretics:** Shepard once changed minds without their consent. This matters most in Synthesis.
- **Benefactor:** Ryder knows that this person exists, not who it is.

## Affected events, characters, mysteries and public descriptions

- Adds `data/shared-canon.json`. Unit tests check unique choice IDs, matching world-state values and the conditional fate of Shepard. Full playthrough compatibility still needs review.
- The Control and Synthesis outlines had to change. See [the outlines](../story/outlines.md).
- Existing records about other outcomes stay, since they describe the games.

## Migration plan and unresolved questions

1. Map the choices to the world-state dimensions from PR #7 and extend the checker to this file.
2. Add source records for asari and krogan lifespans before any living witness of the war appears.

## Human approval (PR link and reviewer)

The maintainer supplied the choices on 2026-12-24. The same day they accepted the delegated answers, the era and Shepard's natural lifespan after Destroy. Formal acceptance of this ADR is pending.
