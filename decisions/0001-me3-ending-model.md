# ADR-0001 — How Continuum handles the Mass Effect 3 endings

[Polski](0001-me3-ending-model.pl.md)

Status: proposed
Date: 2026-12-24
Owner: @Komatbed
Related issue / PR: evidence in [PR #5](https://github.com/KomatbedCorp/mass-effect-continuum/pull/5), [PR #7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) and [PR #9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), all unmerged
Supersedes: none

**Spoilers for the whole trilogy.** The maintainer chose Model A on 2026-12-24. The record stays `proposed` until this PR is reviewed and the evidence it cites is on main.

## Question and constraints

The four endings leave four different galaxies. Before Continuum can have an era, a political map or a cast, the project must decide which of them the text describes. Two questions need separate answers:

1. **Model:** does the story cover several endings, one ending, or a shared future reached from several endings?
2. **Branch:** if one ending, which one?

Constraints already in the [constitution](../governance/constitution.md): choices must matter and no ending may be erased by a hidden retcon (rule 2), no omnipotent conspiracies (rule 5), a centuries-long gap needs a credible history (rule 6), and the story needs a real ending (rule 9). Continuum is prose, so a reader gets one text and cannot import a save.

## Evidence and IDs (K/O/T/R/H/F)

The IDs below live in the open PRs, not yet on main. All are `proposed` and rest on transcripts, guides or press reports, not on a fresh playthrough.

| Finding | IDs |
|---|---|
| Destroy eliminates the Reapers, but also EDI and the geth that survived Rannoch. Shepard dies in some variants and is seen breathing in another. | K: CLM-ME3-DESTROY-REAPERS, CLM-ME3-DESTROY-SYNTHETICS, CLM-ME3-DESTROY-DEATH, CLM-ME3-DESTROY-BREATH |
| Control costs Shepard's biological life. A Shepard-derived intelligence directs the surviving Reapers, which help rebuild. | K: CLM-ME3-CONTROL, CLM-ME3-CONTROL-REBUILD |
| Synthesis costs Shepard's life and changes organic and synthetic life. Surviving Reapers help rebuild. | K: CLM-ME3-SYNTHESIS, CLM-ME3-SYNTHESIS-REAPERS |
| Under Refusal the harvest continues. Only a later civilization benefits from Liara's archive. | K: CLM-ME3-REFUSAL, CLM-ME3-REFUSAL-ARCHIVE |
| The cancelled game reportedly acknowledged different endings and narrowed the differences over centuries; another account describes different timelines. The two accounts are not reconciled. | R: CLM-UNIVERSE-ENDINGS-RUMOR; T: CLM-UNIVERSE-CHOICE-TIMELINES, CLM-VALENTE-ENDINGS-WORK |

What the cancelled game planned is context, not a reason to choose a model.

## Options (including doing nothing)

### Model A: separate histories for each ending

Continuum exists in parallel versions, one per supported ending.

- **For:** the most faithful to player choice. Nothing is averaged out.
- **Against:** the largest workload. The Reapers are gone in one version and active in two, so the balance of power, the antagonist's options and the climax all differ. These are separate plots, not variant scenes. Three endings, three Rannoch outcomes and two genophage outcomes already make 18 combinations, before any character's fate.
- **Main risk:** no version gets finished.

### Model B: one declared branch

The text follows one ending, named openly at the start as this project's fan continuity. Other endings stay valid and are not retold as mistakes, dreams or simulations.

- **For:** consequences can be concrete, and loss keeps its weight. One history can be checked for continuity and finished.
- **Against:** readers who chose another ending do not see their own galaxy. The choice will be disputed.
- **Main risk:** the branch reads as a verdict on the "right" ending. An explicit note and respectful wording reduce this, but do not remove it.

### Model C: one common future after divergent histories

Different endings lead, over centuries, to broadly the same present.

- **For:** the widest audience, and one main plot.
- **Against:** it must explain how the Reapers stop mattering after Control and Synthesis, how synthetic life regains a major role after Destroy, and what became of Synthesis itself. Each explanation needs its own causal history. In prose, the remaining differences either appear on the page, which leads back to Model A, or stay vague.
- **Main risk:** the hidden retcon that rule 2 forbids, with elapsed time used as a reset.

### Do nothing

Research can continue, but the era, factions, Liara's later life and any geth role stay blocked. Scenes drafted now could need rewriting.

### Comparison

Editorial judgement, not measurement.

| Criterion | A: separate | B: one branch | C: common future |
|---|---|---|---|
| Consequences stay concrete | Strong | Strong | Weak |
| Includes players' different endings | Strong | Weak | Medium |
| Continuity workload | Very high | Lowest | High |
| Chance of a finished story | Low | High | Medium |
| Risk of breaking rule 2 | Low | Low if declared | High |

## Chosen option and reasoning

**Chosen by the maintainer: Model A, separate histories for each ending.**

The draft had recommended Model B with Destroy, mainly because one history is easier to finish. The maintainer chose the model that leaves no supported ending out and does not flatten their differences. The cost is known: several plots instead of one. The scope below is a proposal for keeping that cost manageable, and is **not yet approved**.

### Proposed scope

1. **Three versions:** Destroy, Control and Synthesis. Each has its own causes, central conflict and complete ending. None is presented as the true one.
2. **Refusal stays outside the three.** No surviving current-cycle civilization is established, so it could at most become a separate short text about the later cycle.
3. **One declared history per version.** Each version fixes one Rannoch outcome, one genophage outcome and one Shepard fate. This gives three histories to maintain instead of 18 combinations. The specific outcomes need their own decision.
4. **Shared questions, not shared events.** All versions ask who has the right to secure peace, and at what price. An event may recur only if each version gives it its own cause.
5. **One version at a time.** Outline all three briefly, then finish one before drafting the next, so that a complete story exists early.

### What makes each version distinct

These are starting points for discussion (F), not approved plots.

| Version | Situation inherited from the ending | Question the story could ask |
|---|---|---|
| **Destroy** | No Reapers, and no EDI or surviving geth. Recovery depends on the survivors. | Who answers for a victory paid for with allies' lives? |
| **Control** | Reapers remain, directed by a Shepard-derived intelligence. | Can peace be legitimate if nobody can refuse its guardian? |
| **Synthesis** | Organic and synthetic life has been changed. Reapers remain as helpers. | What do people owe each other after a change nobody consented to? |

### Rules that follow

- Any later synthetic people in the Destroy version must be new, not a backup of Legion, EDI or the lost geth.
- The guardian in Control needs stated goals and limits, or it settles every conflict (constitution, rule 5).
- Synthesis needs an agreed description of what changed before any scene is written.
- Every future scene, event and character state carries an `me3_ending` condition unless it holds in all three versions.

**The Last Ark can stay a single story.** The quarian ark's passengers and Ryder cannot be presumed to know how the war ended. One text can precede all three versions as long as it does not establish contact with the Milky Way.

## Consequences by world-state (ME3/MEA)

- **`me3_ending`:** Continuum records use `destroy`, `control` or `synthesis`. Records about `refusal` stay, since they describe the games.
- **`rannoch`:** one outcome per version, still open. Whatever is chosen, surviving geth are lost in Destroy.
- **`genophage` and Tuchanka leadership:** one outcome per version, still open.
- **`shepard_fate`:** biological Shepard is dead in Control and Synthesis. In Destroy it is open; the breathing scene is not proof of recovery.
- **Relays:** Reapers can help rebuild in Control and Synthesis. In Destroy the work needs other resources and probably more time.
- **Andromeda:** no effect of the Crucible is assumed there. Ryder's choices remain open.

## Affected events, characters, mysteries and public descriptions

- No data records change in this proposal. No event, character or mystery has been approved.
- The identity of the Benefactor (MYS-BENEFACTOR) is unaffected and stays open.
- After acceptance, `story/README.md` and both READMEs should say, in spoiler-light wording, that Continuum has separate versions for different endings.

## Migration plan and unresolved questions

1. The maintainer confirms or changes the proposed scope, including the place of Refusal.
2. PRs #5, #7 and #9 are reviewed, so that the evidence cited here is on main before this ADR becomes `accepted`.
3. A follow-up decision sets the Rannoch, genophage and Shepard outcomes for each version, and the era. A proposal is in [ADR-0002](0002-version-world-states.md).
4. The maintainer reviews the [proposed outlines](../story/outlines.md), followed by the choice of which to write first.
5. A later change of model requires a superseding ADR.

Unresolved: whether all versions share an era and a protagonist, and how far damage to synthetic life reached beyond the known casualties.

## Human approval (PR link and reviewer)

The maintainer chose the model on 2026-12-24. Approval of the proposed scope and of this PR is pending.
