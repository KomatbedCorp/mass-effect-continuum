# ADR-0002 — Starting history of each Continuum version

[Polski](0002-version-world-states.pl.md)

Status: proposed
Date: 2026-12-24
Owner: @Komatbed
Related issue / PR: builds on [ADR-0001](0001-me3-ending-model.md); evidence in [PR #7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) and [PR #9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), both unmerged
Supersedes: none

**Trilogy spoilers. A working assumption: the maintainer chose separate versions, but has not approved the scope or the outcomes below.**

## Question and constraints

ADR-0001 proposes one fixed history per version. Which Rannoch, genophage and Shepard outcomes should each version inherit? The combination must be possible in the games, and must serve the question that version asks.

## Evidence and IDs (K/O/T/R/H/F)

All claims are `proposed` and await a check in the games.

- Rannoch: CLM-ME3-RANNOCH-PEACE, CLM-ME3-RANNOCH-PEACE-PREREQ, CLM-ME3-RANNOCH-GETH, CLM-ME3-LEGION-PEACE, CLM-ME3-TALI-GETH.
- Genophage: CLM-ME3-GENOPHAGE-CURE, CLM-ME3-GENOPHAGE-SABOTAGE, CLM-ME3-MORDIN-CURE, CLM-ME3-MORDIN-PERSUADE.
- Endings: CLM-ME3-DESTROY-SYNTHETICS, CLM-ME3-DESTROY-DEATH, CLM-ME3-CONTROL, CLM-ME3-SYNTHESIS.
- Era: CLM-CHRONO-MEA-2819.

## Options (including doing nothing)

1. **The same Rannoch and genophage outcomes everywhere.** Easy to compare, but the versions would share their main wounds and feel alike.
2. **One deliberate wound per version.** Each version inherits the loss that sharpens its own question.
3. **Do nothing.** Outlines would rest on unstated assumptions.

## Chosen option and reasoning

**None approved. Recommendation: option 2.**

| Dimension | Destroy | Control | Synthesis |
|---|---|---|---|
| `me3_ending` | `destroy` | `control` | `synthesis` |
| `rannoch` | `peace` | `peace` | `geth` |
| `genophage` | `cured` | `sabotaged` | `cured` |
| `tuchanka_leader` | `wrex` | `wreav` | `wrex` |
| `eve_fate` | `alive` | `dead` | `alive` |
| `mordin_at_tuchanka` | `present`, dies | `present`, survives Tuchanka | `present`, dies |
| `mordin_sabotage` | `not_applicable` | `persuaded` | `not_applicable` |
| `tali_at_rannoch` | `present` | `present` | `present`, dies |
| `legion_at_rannoch` | `present`, sacrificed | `present`, sacrificed | `present` |
| `shepard_fate` | `dead` | `dead` | `dead` |
| **The wound** | The geth made peace and were then lost to the victory. | The cure was a lie, and the guardian's memory may hold the truth. | The Migrant Fleet was destroyed before the change that was meant to end such wars. |

**Why Shepard is dead in all three.** Control and Synthesis require it. In Destroy it is a choice: it avoids treating the breathing scene as a promise and leaves the story to new characters. The intelligence in Control is a separate character, not Shepard's survival.

**Era.** All versions are set after the events of *Mass Effect: Andromeda*, so more than 633 years after the war. This lets The Last Ark come first. No exact year is proposed. The choice follows from the 2819 opening of Andromeda, not from the reported plans of the cancelled game.

## Consequences by world-state (ME3/MEA)

- The outcome "quarians win, geth destroyed" appears in no version. It could replace another outcome if the maintainer wants it represented.
- Only Control has a living geth civilization alongside a living Migrant Fleet's descendants.
- Dimensions not listed, including the Council, the rachni and the Collector base, stay `unknown` and must not be used silently.
- Ryder's choices stay open. Only the Synthesis outline depends on contact with Andromeda.

## Affected events, characters, mysteries and public descriptions

No data records change. [The story outlines](../story/outlines.md) use this table. The Benefactor stays unidentified.

## Migration plan and unresolved questions

1. The maintainer confirms or changes each column.
2. Verify in the games that each full combination can occur, especially peace on Rannoch with a Destroy variant in which Shepard dies, and the conditions for Eve's survival.
3. Add source records for asari and krogan lifespans before any living witness of the war appears.
4. After approval, add conditional records to the data files.

## Human approval (PR link and reviewer)

Pending. To be completed by the maintainer.
