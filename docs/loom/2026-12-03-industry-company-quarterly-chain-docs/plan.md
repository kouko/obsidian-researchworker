# Industry and company research that include each other, one cycle per quarter — plan
intent: 2026-12-03-industry-company-quarterly-chain-docs@0ed0e72
spec: docs/loom/2026-12-03-industry-company-quarterly-chain-docs/spec.md@a272c9d
charter: 1.1

## Task DAG

**W1-01 Company-side workflow wording in equity-research-us**  after: none  acceptance: 1, 2, 5, 7, 8
- Files: obsidian-finance/skills/equity-research-us/SKILL.md, obsidian-finance/skills/equity-research-us/references/industry-and-competition.md
- Test: A1 positive: acc_company_publish_peer_kind; negative: acc_peer_as_financial_original_blocked. A2 positive: acc_next_quarter_no_payload_gaps; negative: acc_payload_in_sources_gap. A5 positive: acc_company_cites_industry; boundary: acc_claim_after_cutoff_withheld. A7 positive: acc_company_forecast_revision_keeps_prior; boundary: acc_no_update_unasked. A8 positive: acc_single_stock_asks_first; negative: acc_declined_peer_comparison.
- Risk: agent-decided — wording only beside existing paragraphs (REQ-1, REQ-2, REQ-5, REQ-7, REQ-8 Design decision); no validator text weakened.

**W1-02 Industry-side cycle wording in industry-research**  after: W1-01  acceptance: 3, 4, 6, 7, 10
- Files: obsidian-finance/skills/industry-research/SKILL.md
- Test: A3 positive: acc_list_ask_once_then_run; negative: acc_select_none_no_company. A4 positive: acc_auto_expand_one_level_capped; boundary: acc_auto_expand_without_limit_asks. A6 positive: acc_recap_revision_retains_prior; boundary: acc_recap_names_missing_company. A7 positive: acc_outlook_revision_keeps_prior; boundary: acc_no_update_unasked. A10 positive: acc_resume_first_unfinished; boundary: acc_resume_all_done_goes_to_recap.
- Risk: agent-decided — sequential after W1-01 because both cross-reference the hand-off; progress uses existing `pending` list and vault existence (REQ-10).

**W2-01 Bump obsidian-finance to 0.3.0**  after: W1-02  acceptance: 9
- Files: obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, obsidian-finance/package.json, .claude-plugin/marketplace.json, obsidian-finance/README.md, README.md, docs/migration.md
- Test: A9 positive: test_package_identity_keeps_repository_and_other_hosts; negative: full_package_suite_no_new_scripts.
- Risk: agent-decided — minor bump for new documented capability per AGENTS.md rule 6; no CHANGELOG exists.

**W2-02 Graduate the peer-issuer probe into the package suite**  after: W2-01  acceptance: 1
- Files: docs/loom/2026-12-03-industry-company-quarterly-chain-docs/evidence/probes/test_peer_source_issuer.py, `obsidian-finance/tests/test_peer_source_issuer.py`
- Test: A1 positive: test_peerregistration_issuer_stayssubject; negative: test_issuerpin_negated_rejected.
- Risk: agent-decided — probe caught a defect on this change (review.probe-graduation); move it unchanged except its repo-root path.

## Simplicity check
- none found

## Questions asked
① — what — 「如果我的目的是整合到 skill 裡的話？」
① — consequence — 「是 A 照上述確認,C 暫緩」
② — behaviour — 「交叉分析專門一篇筆記沒有意義吧」
② — what — 「我原本的意圖是 一個完整的產業分析應該要包含產業內以及相關供應鏈的主要公司分析 而 公司分析應該要包含產業分析」
② — what — 「好 就用 B + 產業回顧, 單一個股沒有產業研究時 先詢問使用者是否要先做產業研究」
② — what — 「用建議的,列出清單後詢問一次」
② — what — 「我覺得除了列出清單外 也許也可以自動在研究過程中發現供應鏈並自動展開公司研究 我希望保留這種選項」
② — what — 「好 只展開一層加家數上限」
② — what — 「好 加進度存檔 但是我不希望又搞出複雜的程式解析 有簡單的方法嗎」
② — consequence — 「是,照建議開始實作」

## Risks
1. Acceptance lines 1-8 and 10 are agent behaviour; they are proven only by a fresh-context acceptance run, not by unit tests.
2. A full live run needs SEC and AAR data; the acceptance run may reuse the pilot's captured payloads offline.
3. Docs rely on agents following them; no stop-hook enforcement (user deferred).
