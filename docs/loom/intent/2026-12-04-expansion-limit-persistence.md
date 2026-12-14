# 自動展開上限記入待辦清單、還原對抗程式的 concern 行
originator: kouko
kind: product
needs-design: no — 行為已由 2026-12-03-industry-company-quarterly-chain-docs 的已確認規格定義（REQ-10 與 Design decision「Progress」）；本變更修正外掛說明文字使其符合該規格，不新增介面、狀態或筆記
evidence: [obsidian-finance/skills/industry-research/SKILL.md, obsidian-finance/tests/test_peer_source_issuer.py]
status: confirmed 2026-12-04
publication: automatic — authorized 2026-12-04 by kouko（使用者選「先不發,修好再一起發」；本分支修好後只開一個 PR）

## Problem
2026-12-03-industry-company-quarterly-chain-docs 的第三次驗收與第三輪審查發現兩個缺陷：

- 自動展開中斷後接續時，agent 不知道家數上限：上限只在對話開始時說明，沒有寫進待辦清單或任何地方；產業研究選進上限內的公司也沒有寫成待辦條目。接續的 session 只能問使用者上限或猜測，違反驗收第 10 條（不需使用者說明進度），且可能展開超過上限。
- 上一個變更畢業成對抗程式的回歸測試，在一個修正提交裡依審查 nit 移除了開頭說明「防什麼缺陷」的行；finalize 檢查要求測試檔前 20 行有那一行，目前本變更無法取得審查證明。

## Proposed outcome
修正後：自動展開在第一次發布時把上限與上限內的產業研究公司寫進待辦清單；接續的 session 讀取記錄的上限並繼續，不問使用者；測試檔還原 concern 行；finalize-review 通過；只開一個 PR。

## Acceptance
1. 新 session 中使用者說「繼續」一個中斷的自動展開產業季時，agent 從待辦清單讀取記錄的上限與上限內的產業研究公司，從第一家未完成的公司繼續，不問使用者上限或進度。
2. obsidian-finance/tests/test_peer_source_issuer.py 前 20 行有非空 `# concern:` 行，finalize-review 的 adversarial.proportionate 通過。
3. 沒有新增程式、指令或進度檔案；套件測試全部通過；外掛版本依 repo 規則升版（patch）。

## Constraints
- user-decided — 「先不發,修好再一起發」：本分支先不開 PR；另開一個變更修這兩點，重新完整審查後只開一個 PR。
- 不改已確認的規格（REQ-10）；本變更只讓外掛說明文字與之一致。
- 修正限於 obsidian-finance/skills/industry-research/SKILL.md、測試檔前 20 行的 concern 行，以及版本記錄位置。

## Out of scope
- 「提早回顧後剩餘公司繼續研究」的 nit：記錄在本變更報告，不在本變更修。
- 2026-12-03-industry-company-quarterly-chain-docs 已確認範圍以外的任何新行為。

## Open questions
- none