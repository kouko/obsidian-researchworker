# 自動展開上限記入待辦清單、還原對抗程式的 concern 行 — acceptance test evidence

Tried on 2026-12-04, in a clean copy of the project at d66d44c (`git worktree add /tmp/acc-clean-2026-12-04-expansion-limit d66d44c` from
`/Users/kouko/.herdr/worktrees/obsidian-researchworker/us-stock-again`). The earlier uncommitted partial evidence file left by an interrupted tester was not trusted; every check below was redone in the clean copy and captured here.

Setup check (per the repo's own instructions, docs/loom/KICKOFF-DEFAULTS.md:12): `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` runs cleanly in the clean copy with host python3 + pytest 9.1.1; the repo needs no other install step. `/Users/kouko/rail-pilot-vault` was never read or written in any run.

## 1. 新 session 中使用者說「繼續」一個中斷的自動展開產業季時,agent 從待辦清單讀取記錄的上限與上限內的產業研究公司,從第一家未完成的公司繼續,不問使用者上限或進度。

How I tried it: fresh-context reading of ONLY the shipped skill text `obsidian-finance/skills/industry-research/SKILL.md` plus the scenario (limit 3, CSX published, WAB in progress, third in-limit company not started; pending contains `Expansion limit: 3`, `Company quarter: CSX (CSX)`, `Company quarter: WAB (WAB)`). I extracted the automatic-expansion paragraph and the resume paragraph and verified each mandated behaviour by text, in the clean copy, without touching any vault.

What came back:
- First publish paragraph: "At the first publish under automatic expansion, record in `pending` a line `Expansion limit: <n>` and each industry-study company within the limit as a `Company quarter: <name> (<asset-id>)` entry" (SKILL.md:104-106). → records the limit and in-limit companies.
- Resume paragraph: "re-applying the limit recorded in `pending` (the `Expansion limit:` line) in discovery order"; "Resume does not ask the user for the limit or the progress; the limit comes from `pending` and progress from the published company quarters"; "Continue with the first unfinished company" (SKILL.md:135-142). → re-applies recorded limit, asks nothing, continues from first unfinished company.
- Done definition: "A company is done only when `investing/assets/equities/<asset-id>/cycles/<YYYYQq>/` holds a published review" (SKILL.md:143-144).

Named tests (prose pins for the same behaviour): `obsidian-finance/tests/test_expansion_limit_pin.py` — `test_resume_reads_recorded_expansion_limit`, `test_expansion_limit_pin_affirmative_accepted`, `test_expansion_limit_pin_negated_rejected`. Targeted run `python3 -m pytest obsidian-finance/tests/test_expansion_limit_pin.py obsidian-finance/tests/test_peer_source_issuer.py -q -p no:cacheprovider` → `6 passed in 0.16s`, exit 0.

Evidence: verify script output above; SKILL.md:104-106, :135-144; test_expansion_limit_pin.py:47-74.

## 2. obsidian-finance/tests/test_peer_source_issuer.py 前 20 行有非空 `# concern:` 行,finalize-review 的 adversarial.proportionate 通過。

How I tried it: mechanical head read of both test files in the clean copy; then ran both test files. `finalize-review`'s `adversarial.proportionate` checker runs after this report is committed (the checker script is not shipped in the repo, so its equivalent here is confirming the concern lines exist and the tests pass).

What came back:
- `obsidian-finance/tests/test_peer_source_issuer.py:9` — `# concern: A peer filing registered as the researched issuer's` (non-empty, within first 20 lines; restored by commit 89bc53b).
- `obsidian-finance/tests/test_expansion_limit_pin.py:11` — `# concern: industry-research drops or negates the sentence that records` (non-empty, within first 20 lines).
- Targeted run `python3 -m pytest obsidian-finance/tests/test_expansion_limit_pin.py obsidian-finance/tests/test_peer_source_issuer.py -q -p no:cacheprovider` → `6 passed`, exit 0.

Evidence: test_peer_source_issuer.py:9; test_expansion_limit_pin.py:11; targeted test output.

## 3. 沒有新增程式、指令或進度檔案;套件測試全部通過;外掛版本依 repo 規則升版(patch)。

How I tried it: `git diff --name-status 9d83045..d66d44c` in the clean copy; full package-suite run by me (the standing default leaves the suite to `finalize-review`, but the station instructed this run); whole-tree version sweep.

What came back:
- `git diff --name-status 9d83045..d66d44c`: M `.claude-plugin/marketplace.json`, `README.md`, `docs/migration.md`, `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `obsidian-finance/package.json`, `obsidian-finance/README.md`, `obsidian-finance/skills/industry-research/SKILL.md`, `obsidian-finance/tests/test_peer_source_issuer.py`, `obsidian/tests/test_vault_search.py`; A `docs/loom/intent/2026-12-04-expansion-limit-persistence.md`, A `docs/loom/2026-12-04-expansion-limit-persistence/plan.md`, A `obsidian-finance/tests/test_expansion_limit_pin.py`. No new script, command, or progress file; SKILL.md:145 "Keep no separate progress file" is unchanged; the only new code file is a test (plan W1-01 names it as the prose pin).
- Full suite: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` → `605 passed in 74.92s`, exit 0 (clean copy).
- Version records: `0.3.1` in `obsidian-finance/.claude-plugin/plugin.json:3`, `.codex-plugin/plugin.json:3`, `package.json:3`, `.claude-plugin/marketplace.json:12`, `README.md:4` and `README.md:56`, `obsidian-finance/README.md:3`, `docs/migration.md:4`, inventory pin `obsidian/tests/test_vault_search.py:565`. `obsidian-finance` has no CHANGELOG.md. `grep -rn "0\.3\.0"` returns hits only under `docs/loom/`; nothing stale outside docs/loom.
- Patch bump matches AGENTS.md rule 6 (fixes and wording → patch).

Evidence: the three command outputs above, captured verbatim in this section.