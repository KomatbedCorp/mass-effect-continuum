# ADR-0001 — How Continuum handles the Mass Effect 3 endings

[Polski](0001-me3-ending-model.pl.md)

Status: proposed
Date: 2026-12-24
Owner: @Komatbed
Related issue / PR: evidence in [PR #5](https://github.com/KomatbedCorp/mass-effect-continuum/pull/5), [PR #7](https://github.com/KomatbedCorp/mass-effect-continuum/pull/7) and [PR #9](https://github.com/KomatbedCorp/mass-effect-continuum/pull/9), all unmerged
Supersedes: none

**Spoilers for the whole trilogy. This is a recommendation, not an approved choice.**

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

**None chosen yet. Recommendation: Model B, with Destroy as the branch.**

Model B fits a finished literary work best. It pays for its focus openly, by leaving some players' galaxies out, where Model C hides the cost and Model A multiplies it.

The branch is a separate choice:

| Branch | What it gives the story | What it costs the story |
|---|---|---|
| **Destroy** (recommended) | No Reapers to settle every conflict, so people and institutions must. Clear guilt and grief over EDI and the geth. | Surviving geth and EDI are gone. A geth power, prominent in the N7 material and leaks, cannot simply return. |
| Control | A strong question about power and legitimacy under a guardian derived from Shepard. | That guardian must be explained in every crisis, and Shepard's legacy may crowd out the new protagonist (rule 1). |
| Synthesis | The most unusual society, with questions of consent and identity. | Requires defining a changed form of life in every scene, on little published detail. |
| Refusal | A tragic, distant story about inheritance. | No surviving current-cycle civilization is established, so it would be a different project. |

**Strongest objection:** Destroy removes the geth, one of the franchise's best threads. If a geth civilization is essential to your Continuum, choose Control or Synthesis instead. Under Destroy, any later synthetic people must be new, with a history of its own, and not a backup of Legion, EDI or the lost geth.

**The Last Ark can stay neutral.** The quarian ark's passengers and Ryder cannot be presumed to know how the war ended. The story can avoid naming an ending unless it establishes contact with the Milky Way. This lets work on it proceed whichever model is chosen.

## Consequences by world-state (ME3/MEA)

If the recommendation is accepted:

- **`me3_ending`:** Continuum records use `destroy`. Existing records for other endings stay, since they describe the games.
- **`rannoch`:** still open. Peace makes the loss of the geth heaviest; a geth victory means the Migrant Fleet was destroyed as well. Needs its own decision.
- **`genophage` and Tuchanka leadership:** still open. A krogan civil war fits either outcome, with different causes.
- **`shepard_fate`:** still open. The breathing scene is not proof of recovery. In a story set centuries later, Shepard should be a legacy, not a cameo.
- **Relays:** damaged to a degree that varies. Reconstruction without Reaper help needs time, resources and a political price.
- **Andromeda:** no effect of the Crucible is assumed there. Ryder's choices remain open.

## Affected events, characters, mysteries and public descriptions

- No data records change in this proposal. No event, character or mystery has been approved.
- The identity of the Benefactor (MYS-BENEFACTOR) is unaffected and stays open.
- After acceptance, `story/README.md` and both READMEs should name the model in spoiler-light wording.

## Migration plan and unresolved questions

1. The maintainer chooses a model and, for Model B, a branch.
2. PRs #5, #7 and #9 are reviewed, so that the evidence cited here is on main before this ADR becomes `accepted`.
3. Separate decisions follow for Rannoch, the genophage and the era.
4. A later change of model requires a superseding ADR.

Unresolved: whether short companion pieces should show other endings, and how far damage to synthetic life reached beyond the known casualties.

## Human approval (PR link and reviewer)

Pending. To be completed by the maintainer.
