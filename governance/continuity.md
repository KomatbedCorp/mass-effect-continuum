# Continuity and narrative quality standard

## Two independent classifications
Evidence kind: K (published canon), O (official promotion), T (developer statement about development), R (reported leak), H (hypothesis), F (original fan proposal). A source being official does not make an interpretation K. Editorial status: proposed, accepted, rejected, superseded. No accepted hypothesis becomes official canon. Accepted F is only the project's fan continuity.

## Structured records
Use data/sources.json (unique SRC-* IDs; source URL, title, access date, access mode, kind); data/claims.json (unique CLM-* IDs; statement, kind, status, source_ids, conditions, uncertainty); data/timeline.json (unique EVT-* IDs; title, start/end year, status, claim_ids, depends_on, conditions); data/characters.json (CHR-* IDs; states, dates, conditions, evidence); data/mysteries.json (MYS-* IDs; setup, clues, payoff, status). Define world-state dimensions in data/world-states.json. Add evidence and conditions instead of silently assuming a universal ending. Null year = unknown, never invent a date to pass validation.

Conditions are conjunctions of allowed values, e.g. {"me3_ending":"destroy"}. Omission means all variants. Different incompatible condition values can coexist. Dates use in-universe CE years; if a date is uncertain, use a supported range. IDs are stable and never reused.

## Mandatory human review
For each narrative PR, explicitly document:
- **Canon & evidence:** source, passage/timecode, primary versus secondary, known conflicts; separate observation from inference.
- **Chronology & spatial continuity:** date, travel/communication limits, duration, predecessor and successor events, concurrent events.
- **Character continuity:** survival, age/lifespan, location, knowledge available at the time, capabilities, motivation, voice, relationships, change and price.
- **Causality:** goals -> action -> consequence; test how antagonist plans work without knowing the future. Identify why plausible alternatives fail.
- **World-state:** imported ME3 ending and major choices, Andromeda decisions, conditional characters, institutions and consequences.
- **Mystery payoff:** what the reader learns, evidence seeded earlier, alternate interpretations, who knows what and when, no cheap twist.
- **Emotional logic:** relationships, loss, tension, agency, catharsis and meaningful choices; no fanservice as substitute.
- **Rights & release:** original expression, short necessary quotations only, source links rather than copies, EN/PL summaries with matched claims.

Mark each PASS / FAIL / N/A with rationale. P0/P1 block merge. Accepted narrative decisions require an ADR in decisions/. A superseding ADR must link the previous one, name affected scene/claim/event IDs and update their states in the same or coordinated PRs. Unknowns enter the issue backlog. A machine cannot determine whether a plot is good; CI only checks references, schemas, conditional overlap and certain timeline contradictions.

## Scene template
ID; title; status; date/range; location; POV; conditions; character IDs; prior event IDs; scene objective; obstacle; decision; outcome/cost; new information; downstream dependencies; evidence/ADR; unresolved issues.

## Mystery template
Question; evidence already shown; alternative readings; proposed answer; reveal scene ID; consequences; author approval; spoiler level.
