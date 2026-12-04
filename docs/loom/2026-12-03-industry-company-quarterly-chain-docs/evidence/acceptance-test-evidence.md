# Industry and company quarterly chain docs — acceptance test evidence

Tried on 2026-12-04, in a clean copy of the project at b85e767 (third run;
first run at 6708f03, sections 1-10 below; the dated re-run sections at the
end record what was tried again at 5a8e3eb and at b85e767). First run used a detached
`git worktree add` of HEAD in the session scratchpad; the branch checkout was
not used to run anything).

## How the lines were tried — real run versus cold reader

| Kind | Lines | What it proves |
|---|---|---|
| Real run of the shipped helper (`research_store.discover`, `python3 -I`) on copies of the pilot vault | 1 (partly), 2 | The registration shape the docs now prescribe is accepted; the near-misses the docs warn about are rejected |
| Real run of the tests that cover the change, plus `git diff` inspection | 9 | No new program, command or skill; version 0.3.0 everywhere; the change's own tests pass |
| Cold reader: a fresh `sonnet` agent given only the shipped skill folder (no intent, spec, plan, tests, scripts or history) and a scenario, asked for its action plan with quoted sentences | 3, 4, 5, 6, 7, 8, 10 and parts of 1 | What an agent following only the shipped text plans to do. Not an observed end-to-end research session |

No fresh host session ran a full industry quarter plus two company quarters
end to end against live SEC data; that would need live network fetching and
hours of agent work. Line 1 is therefore `partly`.

Setup check: the plugin is a set of Markdown skills plus Python helpers with
no install step beyond the host plugin manager (`docs/migration.md`). In the
clean copy the helper imported and ran under `python3 -I` with no setup;
the targeted tests ran with the repo's documented pytest command shape.

Scripts used (scratchpad, not committed): `probe/run_discover.py` (imports the
shipped `obsidian-finance/scripts/research_store.py` by path and calls
`discover(root, "latest", "2026-12-04T00:00:00Z", candidate_for=(asset, quarter), storage="quarterly")`),
`probe/add_reg.py` (copies the pilot's UNP peer registration, gives it id
`unp-10q-2026q3-probe`, applies one variant, saves it under its SHA-256 name).
Every vault used was a `cp -R` copy of `/Users/kouko/rail-pilot-vault`; the
original was only read.

## 1. 在新的 session 中,agent 只依說明文件,於乾淨測試 vault 完成一個產業研究、一家產業內公司與一家上下游公司的季研究,公司研究發布時沒有出現「同業財報被當成本公司財報」或「方法綁定欄位不符」的錯誤。
- How I tried it:
  - Baseline: discovery on a copy of the pilot vault (CSX = in-industry railroad, WAB = supplier), quarters 2026Q3 and 2026Q4.
  - Added one new peer 10-Q registration to CSX 2026Q3 exactly as the docs now say (`kind: peer_10q`, `issuer: CSX`, payload under `data/raw/`), and three near-misses on separate copies.
  - Compared the documented `analysis_inputs` key list (`equity-research-us/SKILL.md:201-204`) with the enforced set (`research_store.py:262`, `_ANALYSIS_FIELDS = {"kind", "version", "authored_at", "projection", "content_ref", "content_digest"}`, checked at `:266` "frozen analysis identity").
  - Cold reader C1/C2: asked to write the peer registration and the `analysis_inputs` entry from the skill text alone.
- What came back:
  - Baseline: `GAPS []` for csx and wab, 2026Q3 and 2026Q4; decisions `no_analysis_update` for `csx/2026Q3/r1` and `wab/2026Q3/r1`.
  - documented (`10db476a…ebfd.md`): `GAPS []` for 2026Q3 and 2026Q4.
  - peer_issuer (`issuer: UNP`): `Invalid quarter source: source issuer mismatch` (both quarters).
  - payload_in_sources: `Invalid quarter source: unsupported metadata: supply version-1 investing metadata` for the `.json` placed in `data/sources/`.
  - financial_original (peer registered as `kind: financial_original`): discovery returned `GAPS []`. The "ambiguous original filing identity" refusal (`research_store.py:899`) fires only when a review is proposed for publication (`candidate = proposed[2:]`), and I did not run a publish. The condition is armed (two native `financial_original` sources with different `fiscal` in 2026Q3, `:888-895`), but the refusal itself was not observed.
  - Documented key list equals the enforced set exactly.
  - Cold reader C1: `issuer: CSX`, `kind: peer_10q`, payload under `data/raw/`, CSX's own 10-Q `financial_original`, quoting SKILL.md:175-182. C2: exactly the six keys, quoting SKILL.md:201-204.
- Evidence: commands and output above; cold reader transcript summary in "Cold reader answers" below.
- Not covered: a fresh session completing an industry quarter and two company quarters end to end, and the publish-time refusal for the `financial_original` near-miss.

## 2. 上述公司研究發布後,下一季的接續檢查沒有因原始檔放置位置產生的缺口。
- How I tried it: discovery with `candidate_for=(csx, 2026Q4)` and `(wab, 2026Q4)` on the pilot copy, and on the copy with the documented new peer registration; then on the copy with the payload placed in `data/sources/`.
- What came back: `GAPS []` for both companies on the pilot copy and on the documented copy; the misplaced payload produced the invalid-source gap shown under line 1 in 2026Q4 as well.
- Evidence: commands and output above.

## 3. 產業研究發布前,agent 列出建議研究的產業內公司與上下游公司及每家要引用的產業結論,並詢問使用者一次要研究哪幾家,選定的公司記在產業研究的待辦清單;使用者選定後,agent 依序完成選定公司的完整季研究,再做產業回顧,過程中不需使用者逐家下指令。
- How I tried it: cold reader S1 ("Research the US freight rail industry for 2026Q3", then picks a railroad and a supplier).
- What came back: before the first publish, propose in-industry and direct supply-chain companies with claim IDs and ask once (industry-research SKILL.md:92-94); record each pick in `pending` as `Company quarter: <name> (<asset-id>)` then publish (:95); run equity-research-us for each in order at its own cutoff "without asking per company" (:97-99); then the recap. The company study's own industry check finds the industry quarter and does not ask.
- Evidence: cold reader S1.

## 4. 使用者開始時說「自動展開」並給家數上限時,agent 不詢問清單,自動依序研究產業研究與公司研究中發現的產業內公司及直接上下游公司(只展開一層、不超過上限),最後做產業回顧;未給上限時先詢問上限;更上游或超出上限的公司只列出不展開。
- How I tried it: cold reader S2 ("自動展開, limit 2", 4 railroads + 2 suppliers found, plus a supplier-of-a-supplier) and S3 ("自動展開", no limit).
- What came back: S2 skips the selection question, researches 2, lists the other 4 and the supplier-of-a-supplier in the report and `pending` without researching them (:100-104), then the recap. S3 asks only for the limit before starting any company. The reader noted the text does not say which companies fill the limit slots; it chose discovery order and said it would disclose that.
- Evidence: cold reader S2, S3.

## 5. 公司研究的產業與競爭筆記引用公司截止日前已發布的產業結論,並寫明公司與產業一致或背離之處。
- How I tried it: cold reader C3.
- What came back: cite through `cite VAULT MARKET QUARTER CLAIM_ID CUTOFF`; "state where the company is consistent with or diverges from the industry" (industry-and-competition.md:59-61); list adopted claims in an ordinary note without `finance_role` such as `market-claims.md`, and point `candidate_notes` at it (:61-64). The pilot's CSX quarter already has `market-claims.md`, and discovery accepted it (line 1 baseline).
- Evidence: cold reader C3; baseline discovery.

## 6. 列出的公司研究都發布後,同一季的產業研究發布新版本:產業研究中每家公司的筆記摘要並連結該公司的季研究,寫明證實或推翻了哪些產業判斷;產業總覽彙整這些結果;尚未完成的公司被列出;改版前的內容保留在原筆記中。
- How I tried it: cold reader S4.
- What came back: publish the next revision of the same quarter with a later cutoff (:106-107); each `companies` entry summarizes and links the company quarter and states which judgments it confirmed or contradicted; overview summarizes (:108-111); earlier content kept under the same-quarter rule (:113, :82-84); unfinished companies stay in `pending` and are named in the report (:113-114); "Do not write a separate cross-analysis note." (:114).
- Finding raised by the reader: :106 ("After the selected company quarters are published") and :124 ("when all are done, publish the recap") read as "the recap waits for every company", while :113-114 handles unfinished companies in the recap. The text never says when a recap with unfinished companies is published (spec UI flow "Recap with a company missing": the user asks for it).
- Evidence: cold reader S4, ambiguity 1.

## 7. 財報公布前,使用者要求更新預測時,公司的前瞻預測筆記與產業的展望筆記以新版本更新,更新前的預測仍保留,之後可與實際結果比對。
- How I tried it: cold reader C5 (company) and S6 (industry).
- What came back: company: "publish an updated forward forecast with the latest eligible data as a new review of the same quarter. Keep the earlier forecast so it can be compared with actual results." (equity-research-us SKILL.md:329-331). Industry: "publish an outlook revision with the latest eligible data, keeping the earlier forecasts for later comparison" (industry-research :115-117). Both readers planned a new version and keeping the old forecast. S6 reader noted the text does not name which quarter's study receives the outlook revision.
- Evidence: cold reader C5, S6.

## 8. 使用者要求研究單一個股而所屬產業沒有產業研究時,agent 先詢問是否要先做產業研究;使用者拒絕時,公司研究照常進行,在產業與競爭筆記中做同業與需求指標比較,並註明沒有產業研究。
- How I tried it: cold reader C4 ("Research CSX 2026Q3", no industry study, user declines).
- What came back: check `investing/industries/<market>/` for the calendar quarter containing the fiscal period end; ask once; on decline continue with the peer and demand-indicator comparison, "stating that no industry study was available" (equity-research-us SKILL.md:34-41).
- Evidence: cold reader C4.

## 9. 沒有新增程式、指令或 skill,也不產生單獨的交叉分析筆記;套件測試全部通過;外掛版本依 repo 規則升版。
- How I tried it:
  - `git diff --name-status main...HEAD`: added files are only the three loom docs and `obsidian-finance/tests/test_peer_source_issuer.py`; modified shipped files are the three skill texts and version records. No file under `scripts/`, no new skill folder, no command.
  - Version: `0.3.0` in `.claude-plugin/marketplace.json:12`, `obsidian-finance/.claude-plugin/plugin.json:3`, `obsidian-finance/.codex-plugin/plugin.json:3`, `obsidian-finance/package.json:3`; README.md, obsidian-finance/README.md and docs/migration.md mentions moved 0.2.1 -> 0.3.0; `git grep -n "0\.2\.1" -- '*.md' '*.json'` outside `docs/loom/` returns nothing. obsidian-finance has no CHANGELOG.md. Minor bump matches AGENTS.md rule 6 (new capability).
  - Cross-analysis: the only mention in shipped skills is the prohibition at industry-research SKILL.md:114.
  - Tests covering this change: `python3 -m pytest obsidian-finance/tests/test_peer_source_issuer.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider` -> `46 passed in 5.57s`.
  - Full package suite (`python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`) was not run here; it runs in the automated check before acceptance, which blocks the change on failure.
- Evidence: output above.

## 10. 公司研究做到一半中斷時,使用者在新 session 說「繼續」該產業季研究,agent 從第一家尚未完成的公司接著做,不需使用者說明進度,也沒有新增程式或進度檔案。
- How I tried it: cold reader S5 (`pending` = csx, wab; csx 2026Q3 folder with a published review; no wab folder).
- What came back: read `pending` from `resume` and company reports (:119-120); csx done because its fiscal-quarter folder holds a published review (:120-123); continue with wab without asking; "Keep no separate progress file." (:124). The reader noted "published review" does not say whether a partial review counts.
- Evidence: cold reader S5.

## UI flows of the spec
- Industry study, Selection, Automatic expansion, Automatic expansion no limit, Resume, Company study, Industry recap, Pre-earnings update, Single stock no industry study, User declines: covered by the cold reader answers under lines 3-8 and 10.
- Selection none: industry-research SKILL.md:96 "If the user selects none, publish without company entries and start nothing."; cold reader C6 below.
- No company identified, Claim not yet public at the company's cutoff, Next quarter: cold reader C6, C7, C8 below; Next quarter discovery also under line 2.
- Recap with a company missing: see line 6 finding.
- C6 (no company identified): reader published without company entries and started nothing (:96), but said the text is silent on an empty candidate list and that the report saying "no company was selected and why" would be its own judgment call, not something the skill requires.
- C7 (claim not yet public at the company's cutoff): withhold the citation and explain the missing evidence (industry-research :134-135); continue with issuer evidence and report the market evidence gap (industry-and-competition.md:65-66).
- C8 (next quarter): "The next quarter's study starts from the recap." (:117); `resume` for the requested and previous quarter.

## Cold reader answers (summaries)
Industry reader (S1-S6) and company reader (C1-C5), fresh `sonnet` agents, allowed only `obsidian-finance/skills/`. Quoted lines refer to the files at 6708f03. Ambiguities they reported:
- industry-research SKILL.md:106 / :113 / :124 — when a recap with unfinished companies is published.
- :101-103 — which companies fill the automatic-expansion limit; whether companies found in company reports count toward the same limit.
- :95-96 vs :103-104 — `pending` format for over-limit or deeper companies, and when expansion-found companies are added.
- :120-121 — whether a partial review counts as "published review" for resume.
- :115-117 — which quarter's study receives the outlook revision.
- equity-research-us SKILL.md:175-182 — the field naming the payload path (`raw_ref`) is not in the skill text itself (it is in the README the skill points to, which the reader was not allowed to open).

## Re-run on 2026-12-04, at 5a8e3eb

Fix range ba2db2a..5a8e3eb (`git diff --name-status`): `M obsidian-finance/skills/equity-research-us/SKILL.md` (only :33-41, the industry-study lookup), `M obsidian-finance/skills/industry-research/SKILL.md` (:96-134: no-company case, limit fill order, `Company quarter:` / `Not expanded:` entries, early recap, resume counting), `M obsidian-finance/tests/test_peer_source_issuer.py` (docstring only). Clean copy: detached `git worktree add` of 5a8e3eb. Two fresh `sonnet` cold readers, allowed only `obsidian-finance/skills/`: industry reader (S1-S6) and single-stock reader (C1-C4).

- 1: re-tested — real publish, `probe/republish.py` (reads the current CSX 2026Q3 review r1 and calls the public `research_store.publish(root, "csx", review, {}, publication_snapshot(root), "probe-run-1", complete=False, storage="quarterly", company_name="CSX Corporation", ticker="CSX")` with id `r2probe`, predecessor r1, every unit retained). Fresh pilot copy plus the documented peer registration (`add_reg.py documented`): `PUBLISHED ['review', 'run', 'status']`. Fresh pilot copy plus the same peer registered `kind: financial_original` (`add_reg.py financial_original`): `REFUSED ValueError ambiguous original filing identity`. That closes the near-miss left open in run 1. Frozen identity: `_ANALYSIS_FIELDS` (`research_store.py:262`) still equals the list at equity-research-us SKILL.md (registration paragraph unchanged by the fix). Still not covered: a fresh session completing all three studies end to end, so `partly`.
- 2: re-tested — after the successful publish above, `run_discover.py` on that copy: csx 2026Q3 `GAPS []`, csx 2026Q4 `GAPS []`. The payload-placement near-miss result from run 1 still stands (helper and placement text unchanged).
- 3: re-tested — industry reader S1: propose with claim IDs and ask once (industry-research :94-95); `Company quarter: CSX (csx)` etc. then publish (:95); each company in order without asking (:99-101); CSX's study does not ask about the industry because "that originating industry quarter satisfies this check without a question" (equity-research-us :37-39); recap after both (:112-113).
- 4: re-tested — S2 (limit 2, discovery order UNP, CSX, NSC, CPKC, WAB, TRN, then a new supplier from CSX's report and a supplier-of-a-supplier): researches UNP and CSX (`Company quarter:` added before researching, :105-108); NSC, CPKC, WAB, TRN, the new supplier (same limit, already full, :106-107) and the deeper company written `Not expanded: <name> (<asset-id>)`, never researched this cycle (:108-110). S3: asks only for the limit (:101-103).
- 5: carried over — `references/industry-and-competition.md` is not in the fix range.
- 6: re-tested — S5: after both, the next revision of the same quarter with a later cutoff; per-company summary, link and confirmed/contradicted judgments; overview summary; earlier content kept (:82-84, :112-122); "Do not write a separate cross-analysis note." (:122); when all are done, "publish the recap without being asked" (:133-134).
- 7: carried over — both forecast-revision sentences (equity-research-us "When the user asks before the next earnings release, publish an updated forward forecast…" and industry-research "…publish an outlook revision…") are outside the changed hunks.
- 8: re-tested — single-stock reader. C1 (nothing under `investing/industries/`): asks once; on decline, peer and demand-indicator comparison stating no industry study was available (equity-research-us :34-43). C2 (user-designated study folder holding a 2026Q3 study): no question (:36-37). C3 (started from an industry-research cycle): no question (:37-39). C4 (only a 2026Q2 industry study): asks once.
- 9: re-tested — fix range touches only the two skill texts and the test docstring; no `scripts/`, skill or command added; `git grep -n "cross-analysis" -- obsidian-finance/skills` -> only industry-research SKILL.md:122 (the prohibition); version unchanged at 0.3.0 (no metadata in the fix range). `python3 -m pytest obsidian-finance/tests/test_peer_source_issuer.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider` -> `46 passed in 4.90s`. Full package suite not run by me; it runs in the automated check before acceptance, which blocks the change on failure.
- 10: re-tested — S6 (`pending`: `Company quarter: CSX (csx)`, `Company quarter: Wabtec (wab)`, `Not expanded: Trinity (trn)`; csx published, no wab/trn folder): reads only `Company quarter:` entries (:127-128); CSX done by the published-review test (:129-132); continues with Wabtec without asking; ignores Trinity (:110); publishes the recap without being asked once Wabtec is done (:133-134); "Keep no separate progress file." (:134).
- UI flows re-tested (industry reader unless noted): Industry study (S1), Selection (S1), Automatic expansion with over-limit companies (S2), Automatic expansion no limit (S3), Resume (S6), Selection none (:96), No company identified (S4: ask nothing, publish without company entries, say why in the report, :96-98), Industry recap (S5), Recap with a company missing (S5: publish with CSX only and name Wabtec, :115-117), Single stock no industry study and User declines (single-stock C1-C4), Next quarter (discovery above; "The next quarter's study starts from the recap." unchanged).
- UI flows carried over: Company study and Claim not yet public (industry-and-competition.md and the `cite` paragraph are outside the fix range); Pre-earnings update (as line 7).

Ambiguities reported by the re-run readers (none blocks an Acceptance line):
- industry-research :112-117 vs :133-134 — after an early recap at the user's request, whether a second recap is published automatically when the remaining companies finish.
- industry-research :130-131 — whether a company quarter saved only as `partial` counts as done for resume.
- industry-research :107-110 — when `pending` is rewritten for companies found in company studies (only the first publish and the recap are named publishes).
- equity-research-us :35-37 — how an issuer maps to a `<market>` industry folder (e.g. whether a rail-equipment supplier belongs to a freight-rail study).

## Re-run on 2026-12-04, at b85e767

Fix range 4947382..b85e767 (`git diff --name-status`): `M obsidian-finance/skills/equity-research-us/references/industry-and-competition.md` (:39-40 adds "When the study runs under industry-research automatic expansion, name the in-industry and direct supply-chain companies found."), `M obsidian-finance/skills/industry-research/SKILL.md` (:107-111 expansion naming and `Not expanded:` at the recap; :116-117 follow-up recap; :129-132 resume reads `Company quarter:` entries plus, under automatic expansion, companies named in notes, re-applying the limit; :135-136 partial review counts as done). The hunk at :107-111 also removed the sentence "Add each chosen company to `pending` as `Company quarter:` before researching it." (present at 4947382 SKILL.md:107). Clean copy: detached `git worktree add` of b85e767. One fresh `sonnet` cold reader, allowed only `obsidian-finance/skills/`, scenarios E1-E4.

- 1: carried over — the registration and `analysis_inputs` paragraphs of equity-research-us SKILL.md are outside the fix range.
- 2: carried over — placement text and helper unchanged. Spot check at b85e767: `run_discover.py` (b85e767 helper) on the published copy `p-documented`, csx 2026Q4 -> `GAPS []`.
- 3: carried over — the ask-once paragraph (:92-101) is outside the changed hunks.
- 4: re-tested — E1 ("自動展開, limit 3"; discovery order UNP, CSX, WAB, NSC; CSX's study finds direct supplier TRN and supplier-of-a-supplier XYZ). Researches UNP, CSX, WAB in order without asking (:99-107); NSC over limit; TRN over limit (company-study finds count toward the same limit, :106-108) and named in CSX's industry and competition note (industry-and-competition.md:39-40); XYZ deeper than one level; all three listed in the report and written `Not expanded: <name> (<asset-id>)` to `pending` at the recap (:108-111); recap published unprompted once the three are done (:138). The reader inferred `Company quarter:` entries for UNP/CSX/WAB at first publish and flagged that the text does not say so under automatic expansion (see 10).
- 5: carried over — the added sentence (industry-and-competition.md:39-40) only adds expansion naming; the "Adopt quarterly market evidence" paragraph is unchanged.
- 6: re-tested — E2 (ask-once, CSX and WAB; CSX done; "publish the industry recap now"; later WAB done). First recap with CSX's summary, link and confirmed/contradicted judgments, WAB named unfinished (:115-117); after WAB, "publish another recap revision that adds them" (:116-117); earlier content kept (:82-84, :123); no cross-analysis note (:124).
- 7: carried over — forecast-revision sentences outside the fix range.
- 8: carried over — equity-research-us SKILL.md is not in the fix range.
- 9: carried over — fix range is two Markdown skill texts only; no script, skill, command, version or test change. `python3 -m pytest obsidian-finance/tests/test_peer_source_issuer.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider` at b85e767 -> `46 passed in 5.53s`. Full suite left to the automated pre-acceptance check.
- 10: re-tested — two settings.
  - E4 (ask-once; `pending` = `Company quarter: CSX (csx)`, `Company quarter: Wabtec (wab)`; CSX review published as partial; no wab folder): CSX done ("A partial published review counts as done", :135-136); continue with WAB without asking; recap unprompted and names CSX's pending questions; no progress file (:139). Works.
  - E3 (automatic expansion, limit 3, interrupted after UNP and CSX; TRN named in CSX's note): continues with WAB and creates no progress file, but the reader could not establish from the text that UNP/CSX/WAB are in `pending` (no instruction writes them there under automatic expansion since the removed sentence), and could not re-apply the limit (:130-131) because the limit is recorded nowhere and :139 forbids a progress file. It said it would "ask the user for the limit once, or leave TRN unresearched". Acceptance 10 requires continuing without the user explaining progress, so this setting is `partly`.
- UI flows re-tested: Selection (E2), Automatic expansion with company-study and over-limit companies (E1), Resume (E3, E4 -> partly), Industry recap (E2), Recap with a company missing (E2). All other flows carried over: their sentences are outside the fix range.

Other ambiguities the reader reported (not affecting a verdict): "the report" at :108-111 does not say industry or company report; after an early recap, the text does not say research of the unfinished companies continues automatically (:115-117, :137); where the recap names a partial company's pending questions (:135-136).
