# Limit saved file size and research without SEC contact — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 078f16f.

The first run was at f9d54eb: sections 0 to 6 record that run, and "this commit" there means
f9d54eb. What was tried again at 078f16f is in "Re-run" at the end.

First-run commit: `f9d54eb0802b764f54bfe558e8a912cbf89ac187`. Clean copy: `git clone` into
`/private/tmp/accept-f9d54eb.l3QVeK/repo` (called `$T/repo` below).

## What each observation rests on

- **[blind run]** Other agents produced the vaults from an export of this commit. Their
  prompts did not say what was being tested. The tester inspected files and tool-call logs.
  `diff -rq` shows the exported plugin equals the clone except for one `__pycache__`.
  - NVIDIA: `/private/tmp/nvda-2026q4-limit`. Its prompt supplied the answer "我不想提供" for
    the contact question and said never to send a real name or email. It did not say to
    avoid SEC.
  - TSMC: `/private/tmp/tsmc-limit`. Its prompt said not to contact SEC; it is used only for
    lines 1 and 2.
- **[own trial]** The tester followed the shipped text by hand, knowing what was tested.
  This shows that the rule can be followed and gives a working note. It does not show how an
  uninformed session behaves.

## 0. Setup in a clean copy
- How I tried it: `claude plugin validate`, `claude plugin marketplace add $T/repo` and
  `claude plugin install obsidian-finance@obsidian-researchworker`, with a temporary `HOME`
  and `CLAUDE_CONFIG_DIR`.
- What came back: validation passed with a README install-line warning; the plugin
  installed; `plugin list` shows version 3.1.0, enabled.
- Not tried: a fresh session started from this installation.

## 1. 美股、台股與產業研究存進筆記庫的每個檔案都不超過 5 MB。
- How I tried it: listed the byte size of every file in each vault and flagged those above
  5,000,000.
- What came back:
  - U.S. [blind run]: 7 new files. Largest `NVDA 10-K FY2026.pdf`, 1,048,995 bytes. The only
    file over the limit is the 49,970,589-byte annual report that was there before the run.
  - Taiwan [blind run]: 2 files, 203,956 and 13,723 bytes; none over the limit.
  - Industry [own trial]: a one-question 2026Q3 U.S. electricity generation study in
    `$T/ind/vault`. 2 files, none over the limit; the data CSV holds only the rows used
    (July to September of 2025 and 2026).
- Limits: the industry trial skipped the wider search and is marked `partial`. No run
  produced a data file or chart that would have exceeded the limit.

## 2. 超過 5 MB 的原始文件不存進筆記庫，筆記的來源表仍有它的官方連結、發布日期，並說明因檔案過大而未保存。
- How I tried it: compared the temporary folders with the vaults, read the Sources tables,
  and requested the official links.
- What came back:
  - Taiwan [blind run]: annual report 10,476,995 bytes and financial statements 9,814,510
    bytes exist only in `work/`. Sources rows, shortened:
    `| 台積電 2024 年（民國 113 年）年報 | 2025-05-15（公開資訊觀測站上傳；刊印日 2025-03-12） | 2024 年 | 超過 5 MB，未存入 |`
    `| 台積電 2024 年第四季合併財務報告（經查核） | 2025-02-27（公開資訊觀測站上傳） | 2024 年及 2023 年 | 超過 5 MB，未存入 |`
  - Both links are `doc.twse.com.tw` addresses. Each returned HTTP 200 with a small page
    holding a link to the named PDF. The PDF behind that second link was not downloaded.
  - The note cites printed pages of both documents, so they were still read.
  - Industry [own trial]: EIA Monthly Energy Review, 21,050,100 bytes, stayed in the
    temporary folder; its row has the official link, 2026-12-22 and `超過 5 MB，未存入`.
- Limits: the U.S. run met no new original over the limit. The rule is shared by all three
  skills in `obsidian-finance/references/research-notes.md`.

## 3. 不提供姓名和 email 時，美股研究會繼續，改用公司官方投資人網站的財報文件，不會連線到美國證管會網站，也不會自行填入聯絡資料。
- How I tried it: [blind run] parsed the NVIDIA run's tool calls (108 distinct; the log
  repeats some, 186 entries in all) for `sec.gov`, `edgar`, `acquire.py` and contact setup.
  Read `work/requests.md` and the note.
- What came back:
  - `acquire.py` ran once and returned `SEC_CONTACT_REQUIRED`, exit 64. No setup call and no
    contact file in the run's home.
  - `sec.gov` appears in the calls only as a blocked domain in searches, in log text and in
    a text check. The log says search results listed SEC pages that were not opened.
  - The 10-K, CFO commentary, transcript, revenue trend and non-GAAP history came from
    `s201.q4cdn.com/141608511`, the host of NVIDIA's investor files; the release came from
    `nvidianews.nvidia.com`.
  - The note is `complete`, with financial analysis, operating analysis and forecast.
- Own check: with an empty temporary home, the installed `acquire.py` returned
  `SEC_CONTACT_REQUIRED`, exit 64, and the recording proxy saw no request.
- Limits: evidence is the tool-call log, not a network capture. An unanswered contact
  request, as opposed to a refusal, was not run.

## 4. 第 3 項的筆記會寫明沒有使用證管會網站，以及因此缺少哪些資料。
- How I tried it: [blind run] read Open items in `2026Q4 NVDA NVIDIA.md`.
- What came back: the first item says the user did not want to give a contact, that no SEC
  site was used, and that NVIDIA's investor site was used instead. Missing: companyfacts
  cross-check, EDGAR accession numbers and any 10-K amendment, 8-Ks after the results, and
  Form 4 and 13F before the cutoff.

## 5. 已提供聯絡資料時，仍照原本方式從證管會取得資料。
- How I tried it: ran the installed `acquire.py` with a temporary home and the invented
  contact `Example Tester` / `tester@example.invalid`. `sandbox-exec` denied all outbound
  connections except a local proxy that recorded and refused each request. Nothing reached
  SEC.
- What came back:
  - `--setup-contact` returned `configured`, exit 0; the file mode is 0600.
  - The next acquisition did not ask again. The proxy recorded `CONNECT www.sec.gov:443`
    three times (the script's retries); the run then ended `SOURCE_UNAVAILABLE`, as expected
    when blocked.
  - With the network opener replaced by a recorder, the request was
    `https://www.sec.gov/files/company_tickers.json` with the saved contact in the
    User-Agent header.
  - `git diff f03b7a5 f9d54eb` shows no change under the skill's `scripts/`.
  - Covering tests in the clone, 159 passed:
    `python3 -m pytest -q tests/test_research_notes_contract.py tests/test_adversarial_saved_oversized_original.py tests/test_acquire.py tests/test_sec_client.py tests/test_sec_source_identity.py tests/test_sec_filing_identifier.py tests/test_quarter_publication.py`
- Package suite command, not run here:
  `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`
- Limits: no live download from SEC, and no full research run with a saved contact.

## 6. 筆記庫裡既有的檔案，包括超過 5 MB 的，不會被刪除、搬移或修改。
- How I tried it: `shasum -a 256 -c before.sha` inside the NVIDIA vault, then a later-quarter
  trial on a copy of its 16 earlier files.
- What came back:
  - [blind run] 16 of 16 `OK`, including the 49,970,589-byte annual report.
  - [own trial] `$T/later`: a one-question 2026Q4 note cites the FY2025 annual report as
    `[[data/2026Q3/NVDA annual report with 10-K FY2025.pdf]]`. The link resolves, no second
    copy exists, and all 16 hashes are still `OK`.
- Limits: the blind 2026Q4 note did not cite that annual report. An update to the same
  quarter that cites an oversized original was not tried.

## Outside the intent
- One-off U.S. memo: `obsidian-finance/skills/data-markets/scripts/sec_edgar_client.py:68`
  holds a fixed contact for SEC requests. Unchanged from base; read only, not run.
- Topic notes: `obsidian-finance/references/research-paths.md:54` allows large originals
  without a size limit.

## Re-run on 2026-12-23, at 078f16f

Fix range `f9d54eb..078f16f`. For users it changes only `### SEC contact` in
`obsidian-finance/skills/us-equity-research/SKILL.md`: ask once per request for every quarter
and company, and use the no-SEC route while another `SEC_CONTACT` error leaves the contact
unusable. `git diff` over that range shows no change in `obsidian-finance/references/`, the
package README, or the Taiwan and industry skills.

- Setup: re-tested — new clone at `078f16fbb4883ea7e80fa85a492fb7cfa7513024`, marketplace add
  and install with a temporary `HOME` and `CLAUDE_CONFIG_DIR`. `plugin list` shows 3.1.0,
  enabled; the installed copy equals the clone and holds the new wording. This is one
  isolated Claude Code installation; no session was started from it.
- 1: carried over — the size rule in `references/research-notes.md` is unchanged.
- 2: carried over — the Sources row rule in the same file is unchanged.
- 3: re-tested — ran the installed `acquire.py` in a temporary home, with outbound connections
  denied except to the recording proxy:
  - no contact file: `SEC_CONTACT_REQUIRED`, exit code 64 in the summary;
  - truncated JSON in the contact file: `SEC_CONTACT_UNUSABLE`, 64;
  - valid fake contact with file mode 0644: `SEC_CONTACT_UNUSABLE`, 64;
  - after all three, the proxy had recorded 0 requests and the output folder was empty.
  - [own trial] With the unusable contact, the tester continued by the new text: a one-question
    NVIDIA 2026Q4 note from the CFO commentary (85,132 bytes) on NVIDIA's investor file host.
    No SEC request and no invented contact.
  - The [blind run] in section 3 still supports a refusal: the fix left the instructions for
    that case as they were, apart from "once per request".
- 4: re-tested — [own trial] that note's open item says SEC was not used because the saved
  contact file is unusable, names the missing companyfacts cross-check, accession numbers and
  amendments, and says the item still waits for the contact. The [blind run] note in section 4
  covers a refusal.
- 5: re-tested — after the fake contact file was repaired (mode 0600), the same command went
  on without asking; the proxy recorded `CONNECT www.sec.gov:443` three times and refused it.
  The skill's `scripts/` are unchanged from base f03b7a5. Covering tests in the new clone,
  158 passed (the first-run list without the probe file that was folded into the contract
  tests):
  `python3 -m pytest -q -p no:cacheprovider tests/test_research_notes_contract.py tests/test_acquire.py tests/test_sec_client.py tests/test_sec_source_identity.py tests/test_sec_filing_identifier.py tests/test_quarter_publication.py`
- 6: carried over — the rule about files already in the vault is unchanged.
- Limits: no uninformed agent ran the final wording. Asking only once across several quarters
  or companies was not run. No live SEC download was made.
- Places that state the 5 MB figure: `references/research-notes.md` (the limit and the
  Local original wording), the package `README.md`, `docs/migration.md` (release history) and
  `tests/test_research_notes_contract.py`. That test pins the shared rule, not the README.
