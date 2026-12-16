# Finance report reading depth — plan
intent: 2026-12-16-finance-report-reading-depth@d9c5a30
spec: docs/loom/2026-12-16-finance-report-reading-depth/spec.md@b308f1f
charter: 1.1

Current state evidence and the confirmed behavior are in the spec. No runtime, storage, acquisition or full-template redesign belongs to this change.

## Task DAG

### Wave 1 — Shared authoring contract

**W1-01 Shared reading standard and entry integration** after: none acceptance: 1, 2, 3, 4
- Files: `obsidian-finance/references/report-writing.md`, `obsidian-finance/skills/us-equity-research/SKILL.md`, `obsidian-finance/skills/tw-equity-research/SKILL.md`, `obsidian-finance/skills/industry-research/SKILL.md`, `obsidian-finance/skills/technical-analysis/SKILL.md`, `obsidian-finance/skills/us-equity-research/references/research-method.md`, `obsidian-finance/tests/test_research_markdown_templates.py`, `docs/loom/2026-12-16-finance-report-reading-depth/evidence/`
- Test: Reuse `test_research_markdown_templates.py`; A1 positive: standalone-reader; boundary: missing-context. A2 positive: eight-role-depth; boundary: navigation-only. A3 positive: numeric-tables; negative: asserted-causality. A4 positive: shipped-links; boundary: technical-prerequisites. Add link-resolution regression; evaluate public/synthetic samples independently.
- Risk: REQ-1–4; agent-decided: one packaged reference, preserving existing headings and source boundaries. Read existing template and technical tests before changes; preserve their coverage. Never copy private vault material into evidence.

### Wave 2 — Release consistency

**W2-01 Publishable finance patch metadata** after: W1-01 acceptance: 4
- Files: `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `obsidian-finance/README.md`, `README.md`, `docs/migration.md`, `obsidian/tests/test_vault_search.py`
- Test: A4 positive: version-parity; boundary: historical-version-preserved. Reuse package/skill inventory tests; verify current finance version mentions and packaged reference resolution in an isolated copy.
- Risk: REQ-4; agent-decided: patch bump for instruction repair; preserve historical migration descriptions and other plugin versions. Update the existing cross-package version inventory assertion without weakening coverage. No finance changelog currently exists; do not create one for this patch.

### Dogfood correction — W1 continuation

**W1-02 Numeric pre-save review repair** after: W1-01 acceptance: 3
- Files: `obsidian-finance/references/report-writing.md`, `docs/loom/2026-12-16-finance-report-reading-depth/spec.md`, `docs/loom/2026-12-16-finance-report-reading-depth/evidence/dogfood-numeric-repair.md`
- Test: Retain the installed-session NVDA prose-only comparisons as behavioral RED; run the existing Markdown contract tests, then repeat a fresh installed-session NVDA task and independently inspect material comparison and calculation placement. Do not count structural tests as behavioral GREEN.
- Risk: REQ-3; agent-decided: replace generic guidance in the shared reference only; preserve numeric prose where needed for interpretation and keep the same requirements and review episode. No new runtime check or quotas.

### Approved examples — W1 continuation

**W1-03 Worked authoring examples** after: W1-02 acceptance: 1, 2, 3, 4
- Files: `obsidian-finance/references/report-writing.md`, `obsidian-finance/references/report-writing-examples.md`, `docs/loom/2026-12-16-finance-report-reading-depth/spec.md`, `docs/loom/2026-12-16-finance-report-reading-depth/evidence/`
- Test: Run entry-link tests unchanged; resolve the new bundled example link and independently recompute tables/validate Mermaid. Run a fresh installed-session transfer exercise with another company/question, without the example answer. Preserve earlier failures and limits.
- Risk: REQ-1–4; user approved examples 2026-12-16. Agent-decided: one fictional reference; unchanged behavior, boundaries and unreleased 1.1.1. No templates, private notes or runtime enforcement. Same episode, third functional digest; no fourth round.

### Authorized trunk integration

**W2-02 Integrate concurrent release** after: W1-03 acceptance: 4
- Files: the W2-01 release surfaces, this plan, retained spec and `evidence/trunk-integration.md`.
- Test: Observe stale version assertion fail, update to 1.2.1, rerun inventory, Markdown and oldest-first tests; independently check installed loading before final review.
- Risk: user explicitly authorized round four on 2026-12-16; same episode, no reset. Preserve both branches and historical evidence; adoption remains unconfirmed.

## Simplicity check

- Extend the existing Markdown contract test module instead of adding a separate link-test file — taken
- One shared reference with short entry links rather than per-skill copies or eight new templates — taken

## Questions asked

① — what — 請確認：這就是本輪要做的改版嗎？
① — what — 你希望的是哪一種獨立？
① — what — 整體改版就照這個範圍開始嗎？
② — behaviour — 這些就是你希望之後看到的報告行為嗎？

## Risks

User-decided exception, 2026-12-16: “開第四輪重新驗證吧”. This explicitly overrides the earlier third-round limit for trunk integration and re-verification, without resetting earlier rounds or requirements. The W1-03 third-round statement above records the limit before this exception. Merge authorization (“合併吧”) remains applicable after passing verification.

1. Shared instructions cannot guarantee arbitrary-model output quality; retain separate evidence for guide/link checks, representative writing samples, installed package state and fresh-session behavior.
2. Technical analysis must not acquire context before its existing data prerequisites or broaden authorized local input search; missing context remains an explicit gap.
3. The accepted NVDA sample is private user material; use public or synthetic examples for committed evidence and retain the existing vault unchanged.
4. The user confirmed package sharing and independently readable reports with purpose-specific depth. Research cost caps, stopping rules, template redesign and runtime changes remain outside this change.
5. Documentation volume is an explicit cost: one shared reference replaces duplicated guidance; no quality scoring engine, parser or diagram quota is introduced.
6. Integration exposed a stale finance-version expectation in the cross-package inventory test; W2 now includes that existing assertion. Mermaid tests require a writable task-local cache; use the installed pinned renderer without changing product code or global settings.
