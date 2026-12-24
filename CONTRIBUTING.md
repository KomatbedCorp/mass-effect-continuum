# Contributing / Zasady współpracy

All accepted changes must go through a pull request. The project maintainer (@Komatbed) is responsible for editorial acceptance; automated checks and AI review are not substitutes for human judgment.

## Workflow
1. Search open issues and accepted decisions. Open an issue describing the question, source or contradiction; cite evidence.
2. Create a branch from current main: research/, story/, fix/, docs/ or governance/ followed by a short slug.
3. Propose alternatives before committing to a major plot decision. Copy [decision template](decisions/TEMPLATE.md) to a uniquely numbered ADR. Maintain links and data records.
4. Write focused, original changes. Do not commit copied protected material or external unpublished leaks. Mark draft hypotheses and note evidence limitations.
5. Run checks locally. Submit a PR using the template; include affected records, before/after state and explicit spoiler warnings when appropriate.
6. Review: evidence, causal logic, continuity, character arc, rights, clarity, language consistency. Resolve every blocker with an actual fix or a documented author-approved exception.
7. A human maintainer accepts the PR; squash merge is preferred. No auto-merge and no direct edits to main. Changes after approval must be reviewed again.

## Review states
- **Blocker (P0):** contradiction of established canon/accepted fan continuity, impossible chronology, absent essential dependency, invalid attribution, rights violation, or action contrary to the project constitution.
- **Major (P1):** unconvincing motivation, unjustified plot device, missed consequences, inconsistent voice, misleading public wording. Resolve before merge.
- **Minor (P2):** non-blocking language or presentation issue. Document deferral.
- **Question:** requires evidence or author decision; keep unresolved if decisive.

If PR author is the sole maintainer, GitHub does not allow self-approval. A second authorized reviewer is needed for a required-review rule; never bypass the PR gate silently. See [setup](governance/repository-settings.md).

## Contributions and rights
Submitting a contribution signifies you have authority to submit it and agree to the scope in [LICENSE.md](LICENSE.md). Do not grant rights you lack. AI assistance is allowed for brainstorming, drafting and review, but must be disclosed if substantial; the contributor remains accountable for source checks, original wording and consistency. Opinions are welcome; attack arguments, not people.

## PL
Zgłoś problem, utwórz gałąź, opisz poszlaki, przygotuj mały PR i wykonaj testy. Każda istotna zmiana historii wymaga analizy skutków i decyzji autora projektu. P0/P1 blokują merge; zielone CI nie dowodzi sensu literackiego, a AI nie może zaakceptować własnej pracy.
