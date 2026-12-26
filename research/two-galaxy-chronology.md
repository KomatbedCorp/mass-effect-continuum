# Mass Effect chronology — Milky Way and Andromeda

**Proposed research, 24 December 2026. Major spoilers. No selected sequel date or future history.**  
[Polski](two-galaxy-chronology.pl.md) · [Sources](../data/sources.json) · [Claims](../data/claims.json) · [Staged event supplement](chronology-events.proposed.json)

## 1. Method and integration

This is a synchronized chronology, not a reconstruction of cancelled development. Dates are in the fictional universe, not release dates. K records refer to published game lore accessed through public codex transcriptions and summaries; official book listings are O, not a substitute for reading the novels. No future event is accepted.

The supplement contains 24 proposed events with stable IDs. It is intentionally staged in research rather than overwriting data/timeline.json: PR #3 already edits that same file and PR #7 supplies trilogy claims. The supplement references both existing and proposed claim IDs; combine approved source/claim/world-state records before importing these events. Local combined validation is documented in the PR. Ordinary CI does not scan the supplement until it is imported into data/timeline.json. The current schema lacks support for negative BCE dates or precision flags; use null numeric years with an explicit human-readable date label, never encode BCE as CE.

## 2. Milky Way historical anchors

| Date / period | Anchor | Evidence and continuity relevance |
|---|---|---|
| c. 1900 BCE | Tuchanka's nuclear catastrophe | CLM-CHRONO-TUCHANKA-NUCLEAR; krogan history is not simply a product of the genophage. |
| Date not established here | Asari/salarian foundation of the Citadel Council | CLM-CHRONO-COUNCIL. The Council was a political creation and can change, not an eternal natural law. |
| 80 CE | Salarian uplift of krogan during Rachni Wars | CLM-CHRONO-KROGAN-UPLIFT. Establishes historical obligations and power asymmetry. |
| Later, date pending | Krogan Rebellions and genophage | CLM-CHRONO-GENOPHAGE-HISTORY. Do not equate any future civil war with the old Rebellions. |
| Roughly three centuries before the trilogy | Quarian-geth historical conflict | CLM-CHRONO-GETH-CONFLICT. Exact year not adopted. |
| 2148 | Mars Prothean ruins | CLM-CHRONO-MARS-2148 |
| 2149 | Charon relay discovery and Systems Alliance | CLM-CHRONO-CHARON-2149 |
| 2157 | Human-turian First Contact War | CLM-CHRONO-FIRST-CONTACT-2157 |
| 2165 | Human embassy on Citadel | CLM-CHRONO-EMBASSY-2165 |
| 2172 | Initiative planning | CLM-INITIATIVE-2172 (PR #3, pending). |
| Early 2180s | Additional Initiative investment | CLM-FUNDING-EARLY-2180S (PR #3). Neither exact date nor investor identified. |
| 2183 | ME1 and Citadel crisis | CLM-TRILOGY-2183 (PR #7). |
| 2185 | ME2, Collectors and first-wave Initiative departure | CLM-TRILOGY-2185 and CLM-GARSON-DEPARTURE (PR #7/#3). Do not assign an exact order within 2185 without separate evidence. |
| 2186 | Reaper War and Crucible decision | CLM-TRILOGY-2186 and four ending claims (PR #7). The postwar branch diverges here. |
| After 2186 | Reconstruction, transformation or continued harvest | Ending-dependent, no single uniform history. Exact duration and region-by-region outcomes are not established. |
| Future | Continuum | Undated and not approved. |

The old Council, genophage and Morning War explain long-lived institutions and grievances; they are not automatic predictors of a future alliance or racial allegiance. Further history includes Protheans, relay discovery, Ardat-Yakshi, batarian politics and Leviathan-era origins; those require dedicated source audit before adding exact years.

## 3. Heleus historical anchors

| Date / period | Anchor | Evidence and boundary |
|---|---|---|
| c. 1600 BCE according to later codex | Jardaan seeding of angara | CLM-CHRONO-ANGARA-SEEDING. Guide uses a 1600–2400 range without explicit era; do not conflate ancient creation with later deployment of technology. |
| c. 2400 CE according to codex | Scourge devastates Heleus, Jardaan work disrupted | CLM-CHRONO-SCOURGE. Prima lists 2450–2600; retain both as unresolved, not average them. |
| More than a century after the Scourge | Angara recover, reestablish interworld contacts | CLM-CHRONO-ANGARA-RECOVERY. Distinct local institutions, not a single civilization frozen in time. Prima offers 2600–2750 as a guide range, not adopted as exact. |
| About 70–75 years before 2819 | Kett expedition into Heleus | CLM-CHRONO-KETT-ARRIVAL. Guide gives 2749; codex accounts are approximate. |
| 2818–2819 (guide) | First-wave arrivals staggered | SRC-TRILOGY-TIMELINE-PRIMA (PR #7). Do not assign the whole range to Keelah Si’yah; Nexus arrival and Hyperion arrival differ. |
| 2819 | Hyperion reaches Heleus, Ryder becomes Pathfinder | CLM-CHRONO-MEA-2819, CLM-CHRONO-RYDER-SUCCESSION. The year dates the opening, not every quest. |
| MEA main story, exact duration unknown | Initiative builds relations with angara, opposition to Archon's expedition, Meridian | CLM-CHRONO-ANGARA-CONTACT and CLM-CHRONO-MERIDIAN-OUTCOME. Kett empire beyond Heleus is not eliminated by the local victory. |
| Postgame | Ark warning | CLM-ARK-POSTGAME-WARNING, EVT-ARK-WARNING (PR #3). No verified absolute reception date beyond postgame placement, no confirmed cause. |

### Conflicting dates and the missing ark

- The codex and Prima guide disagree or use different event labels for ancient Heleus. In particular, the later codex explicitly uses BCE for angara seeding. The guide's chronology is not a warrant to switch eras. Confirm each entry in the game and inspect guide edition/wording.
- The guide's recruitment interval extending to 2815 is anomalous when compared with the first-wave departure in 2185. Do not adopt it as recruitment during the voyage. Investigate rather than silently correcting a typo.
- The official publisher announces *Nexus Uprising* as a companion novel setting up the events of MEA (CLM-CHRONO-NEXUS-NOVEL), but the full book has not been read for this audit.
- *Annihilation* describes a crisis about thirty years before the Quarian ark's destination (PR #3), not thirty years before a known common date. The exact trip duration and destination date of that ship remain unresolved, as does the connection between the novel's ending and the warning in the game.
- N7 packet codes and the 2026 development accounts are external promotion/testimony, not calendar entries. Do not date a sequel or message transmission from 2819 in an access code.

## 4. Synchronization and the empty centuries

| Window | Milky Way | Andromeda / transit |
|---|---|---|
| 2185–2186 | Reaper threat becomes open war | First wave already in transit; travelers cannot be presumed to know its eventual outcome. |
| 2186–c. 2400 | Unrecorded ending-dependent future | Long voyage; local Heleus history continues independently. |
| c. 2400–c. 2750 | Unrecorded ending-dependent future | Scourge and later local recovery, with uncertain date boundaries. |
| c. 2750–2818 | Unrecorded ending-dependent future | Kett expansion and angaran resistance long predate Initiative arrival. |
| 2818–2819 | Postwar status unknown | Staggered arrival; Hyperion's opening in 2819. |
| After MEA | No confirmed common timeline with Andromeda | Meridian's stewardship, local politics, ark arrival and unanswered mysteries. |

Arithmetic: 2819 − 2185 = 634 calendar years; 2819 − 2186 = 633. These are nominal calendar differences, not precise travel durations or ages. A setting "600+ years after the war" as reported in development is compatible with many dates, not uniquely 2819. The 2819 opening is not 2819 in every future work. Cryostasis interrupts biological aging, not the passage of external calendar time.

## 5. Technology: separate information from transport

| Mechanism | Established fictional capability | What a proposal must prove |
|---|---|---|
| Conventional FTL drives | Drive reduces effective mass, propulsion remains necessary; Initiative designs mitigate charge accumulation (CLM-CHRONO-FTL-DRIVE). | Distance, speed, energy, supplies, maintenance, hazards, acceleration and return route. |
| Mass relays | Established network between nodes; differing range and targeting (CLM-ME3-RELAY-TECH, PR #7). | Endpoint existence, construction/supply chain, range, throughput, control and failure modes. No confirmed direct intergalactic route. |
| Communication buoys | Relay-linked messaging on deployed network, vulnerable to disruption (CLM-CHRONO-BUOY-NETWORK). | Network coverage, latency outside network, maintenance and political control. No confirmed intergalactic buoy chain. |
| Quantum entanglement communicator | In-universe point-to-point messaging across distance, limited bandwidth; requires paired equipment (CLM-CHRONO-QEC-LIMIT). | Which pair was made, carried and retained; functioning counterpart, authority, bandwidth, verification, security, endpoint survival. Not matter transfer; not a real-world claim about quantum physics. |
| Heleus local comms | QEC manufacture constrained; Scourge hampers infrastructure, starships carry messages (CLM-CHRONO-HELEUS-COMMS). | Practical communication constraints remain even in a region with advanced technology. |
| Geth observation array | Near-contemporary survey data attributed to reported geth array (CLM-GETH-ARRAY, PR #3). | Observing another galaxy is not a proven messaging channel, let alone a transport link. |

**Core consequence:** a message can theoretically cross the gap using functioning paired devices without opening a physical route. The existence of QEC alone is not evidence that the Initiative has a live counterpart in the Milky Way. Never replace a missing endpoint with an invented one without marking it as original fan fiction. No N7 packet is assumed to use any particular mechanism.

For each future contact define: send time, receive time, sender and receiver clocks, who has the information and when, mechanism, authentication, latency, throughput, endpoint failure and consequences if the message is false or never arrives. For a journey, separately model departure, transit, arrival, ship resources and intent. Message arrival cannot retroactively inform earlier decisions.

## 6. Future world design constraints (not events)

The 633-year nominal interval after ME3 is a major creative opportunity, not a blank permission slip. Before selecting a fictional era, each supported ending must have independently reasoned changes across five dimensions:

- **Survival / demography:** affected populations, disease and reproductive constraints, cryostasis, life expectancy, generations and diaspora; no exact growth figures without supporting model.
- **Institutions:** wartime emergency structures, succession, legitimacy, constitutional change, local sovereignty and competing interests; no automatic continuation of the Council.
- **Technology:** reconstruction capability, accumulated innovations, resource availability and bottlenecks; no unexplained leap or arbitrary stagnation.
- **Culture and memory:** language, education, traditions, surviving records, contested interpretations of Shepard's legacy; centuries change what people know and believe.
- **Economy and logistics:** productive capacity, energy, infrastructure, migration, trade and dependence on scarce bottlenecks; political power needs material foundations.

Use short-, medium- and long-term milestones only after choosing the ending model. For Refusal, ordinary rebuilding is not a valid shared baseline. Avoid returning everyone to one identical history; earlier choices must leave persistent consequences. The previous PR's manual matrix remains binding during review once accepted.

## 7. Next stage

Accept or revise the research baseline before importing the event supplement. Audit the games, the two full official Andromeda novels, and source discrepancies. Construct character/faction registers with dated states and generation/knowledge constraints; add machine-enforceable cross-state rules in a dedicated technical PR. Only after these steps should a narrative ADR select the era, ending model and central conflict. No future plot has been selected.

### Manual review

Evidence provisional: public sources and explicit discrepancies, direct replay pending. Chronology structurally validated in combined candidate snapshot, numeric BCE limitation documented. Technology and causality: separate communication and physical transport, no invented endpoint. Character state and emotional logic: no new future state, preserve distinct ending outcomes. Rights: original synthesis and links only. EN/PL aligned.
