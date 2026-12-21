# Native summary callouts — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at 78c9fb7.

## Setup
A local clone using hardlinks failed with Operation not permitted. Retried with git clone --no-hardlinks into /private/tmp/callouts-acceptance-clean2 and checked out detached HEAD 78c9fb76a38d00fafaef53b1503bba5e9bc0e703. Initial tracked content was clean. Read root README installation-status caveat and shipped research/markdown skill entries, bundled research example and CALLOUTS.md. No installation, user vault, or cache was used. This is a source-guided exercise, not a fresh-session or desktop-rendering verification.

## 1. Native summary
Produced the synthetic output below using research Step 5 checkpoint 2. Manually checked localized title, exactly one quoted body line, a blank line, then two explanatory sentences outside the block. Bundled example also begins with summary and 結論, and no pin-format obligation remains.

## 2. Optional callouts and ordinary quotation
Used markdown skill Callouts guidance: built-in names default; optional unless domain requires; ordinary quotations can remain plain blockquotes. Output preserves a plain quotation of its own summary, with attribution. It does not add callouts to every paragraph.

## 3. Inventory and selection
Manually enumerated 27 separate table rows:
note; abstract, summary, tldr; info; todo; tip, hint, important; success, check, done; question, help, faq; warning, caution, attention; failure, fail, missing; danger, error; bug; example; quote, cite.
Comma groups share style, with first name as base (13 families). Every row has a use suggestion. Intro explicitly calls these project suggestions, not enforced restrictions or measured improvements. Near synonyms are not classification errors.
Selected missing for absent data, ordinary > for a real verbatim quotation of the synthetic note itself (quote/cite would also be optional), faq for established question/answer, failure for a failed criterion. fail is an equivalent alias; missing does not disprove a claim.

## 4. Release and focused tests
Read obsidian Claude/Codex/package manifests: all 5.2.2. Marketplace obsidian 5.2.2, finance 1.4.0. Root README, three localized plugin READMEs, changelog and migration guide describe 5.2.2; migration explicitly leaves installed loading unverified.
Command:
`/private/tmp/obsidian-callouts-test-env/bin/python -m pytest obsidian/tests/test_skill_inventory.py obsidian/tests/test_vault_search.py::test_inventory_includes_obsidian_knowledge obsidian-finance/tests/test_plugin_metadata.py -q -p no:cacheprovider`
Captured output:
```
...........                                                              [100%]
11 passed in 0.04s
```
Full suite not run by acceptance tester. Station reports package-tests already passed at this exact HEAD; finalize-review will execute its full suite and block acceptance on failure. Full command: python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider.

## 5. New-note flow — actual output
The isolated synthetic-summary.md was authored and then read back with cat:
```markdown
# 摘要格式練習

> [!summary] 結論
> 本文僅示範摘要格式，未進行真實研究。

本練習使用合成內容檢查筆記格式。下列情境不構成任何真實研究結論。

> [!missing] 資料缺口
> 練習未提供資料，不能據此判定主張錯誤。

> 本文僅示範摘要格式，未進行真實研究。

引文來源：本文摘要，逐字引用。

> [!faq] 是否進行真實研究？
> 沒有，這是格式練習。

> [!failure] 未通過的檢查
> 練習要求兩筆資料，實際提供零筆，因此未通過。
```

## 6. Reference flow
Read the shipped CALLOUTS.md via the markdown skill link; selected the four cases recorded in section 3 and used them in section 5. No hard near-synonym distinction was needed.

## 7. Ordinary quotation flow
Copied the synthetic summary verbatim into an ordinary > blockquote and attributed it to this note. Section 5 captures the output. No actual external research claim was invented.

## Privacy and limits
Reviewed publication text: only repository metadata, public source guidance, synthetic illustrative prose and temporary test paths. No secrets, private notes, vault paths or cached content. No fixes performed. No installed plugin, fresh host session or Obsidian visual rendering verified.

