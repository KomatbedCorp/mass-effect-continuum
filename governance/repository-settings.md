# Repository settings and SEO launch checklist

## Main protection (administrator)
Create active ruleset targeting default branch/main: require PR, block force pushes and deletion, resolve conversations, require 1 independent human approving review and dismiss stale approvals, require status check `continuity-check` (after first successful CI appears), require up-to-date branch. CODEOWNERS @Komatbed is the editorial owner once merged; require CODEOWNERS review only if eligible independent owner available. No agent or app bypass. Do not force signed commits unless connector commits and merge method are verified compatible. If sole owner opens own PR, use a second authorized reviewer; do not pretend owner can approve own PR. A narrowly scoped administrator PR-only bypass is a fallback only if explicitly approved; never enable direct pushes. Prefer squash merge; disable auto-merge. Do not call these settings active until verified from GitHub.

## About (recommended)
Description: Unofficial Mass Effect 5 fan story & lore research — Shepard's legacy, Andromeda, Quarian ark, N7 Day and Mass Effect: Universe. EN/PL. Non-commercial.
Topics: mass-effect, mass-effect-5, mass-effect-andromeda, mass-effect-universe, fan-fiction, fan-project, science-fiction, worldbuilding, narrative-design, lore, n7, quarian-ark, continuity.
Website: https://komatbedcorp.github.io/mass-effect-continuum/ only after successful Pages publish.

## Search visibility
After main accepts this PR, enable Pages from main /docs (not a development branch). The lightweight public pages are bilingual, with separate titles, descriptions, canonical and hreflang, sitemap, semantic HTML and link to project. No third-party artwork or tracking. Verify Pages HTTP 200, canonical host and sitemap; if actual published host differs update metadata via PR. Use Google Search Console URL-prefix property where ownership can be verified; submit sitemap, request indexing of EN/PL URLs, measure impressions and clicks, not guaranteed position. Do not create SEO spam, fake backlinks, duplicate keyword pages or misleading leak headlines. Repo About/topics help GitHub discovery, not a guarantee of Google rankings.
