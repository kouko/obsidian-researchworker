# Fix the finance key leak and technical indicators — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at cdd153d.

## Setup

- Fresh `git clone` into a new temporary directory, checked out at
  `cdd153d5c351a281b19fb0414ab9963b75ea4b4e`; the base commit
  `3c15c3f21da5d19fe902c238e8937b0053a49c36` in a second worktree of that clone.
  `git status` in the tested copy was clean at the end.
- The README setup worked as written: `uv run .../edinet_client.py`,
  `uv run .../pack.py --ticker 7203 --pack memo-fetch` and
  `python3 .../ta_compute.py --input ...`. Packages went to a separate uv cache.
- EDINET was never contacted. The unmodified scripts ran with the real
  `requests` 2.33.1, with `HTTPS_PROXY` pointing to a local TLS stub that served
  both EDINET hosts and answered 502 to every other host. `HOME` and the cache
  directory were new for each scenario.
- Fake key: `FAKEkey9f3+/=&%41 zz日本`, chosen so that its raw and URL-encoded
  forms differ. The stub reflected the full request URL, key included, in the
  reason phrase, body and redirect target.
- Leak check: stdout, stderr and every byte of every file created were searched
  for the raw key, three URL encodings and the fragment `FAKEkey9f3`.
  `key_sent` counts requests in which the stub received the key.

## 1. 日本財報來源的任何連線或伺服器錯誤，都不會讓 API 金鑰出現在錯誤訊息、輸出資料或存下的檔案中，且仍看得出失敗原因。

- How I tried it: 66 runs of `edinet_client.py` (63 failures, 3 successes).
  17 failure types, each on `list-filings`, `fetch-statements` and
  `filing-summary`: HTTP 500, 503, 403, 401, 429; `StatusCode` 401, 429, 500 and
  `metadata.status` 400, 404, 500 inside HTTP 200; the key itself as the status;
  HTML; unexpected JSON; redirect loop; redirect to an unreachable host; reset
  connection. Also partial failure, rate limit and rejected key mid-scan, list
  timeout, refused proxy, untrusted certificate, code-list failure, `--quiet`.
  A 120-second download timeout ran separately.
- What came back: no leak and no traceback in any of them. Trimmed:

```text
list-500           rc=1 leaks=[] key_sent=5  "EDINET filing list failed for all 5 dates: HTTP 500 (5 dates)"
doc-500            rc=1 leaks=[] key_sent=1  "EDINET document download for S100ANN1 failed: HTTP 500"
list-401           rc=1 leaks=[] key_sent=1  "EDINET filing list for 2026-12-26 failed: HTTP 401 Unauthorized; check that the EDINET_API_KEY setting is valid"
doc-sc401          rc=1 leaks=[] key_sent=1  "EDINET document download for S100ANN1 failed: HTTP 401 Unauthorized; check that ..."
list-429           rc=1 leaks=[] key_sent=1  "... HTTP 429 Too Many Requests; wait about 60 minutes before retrying (5 dates)"
list-keystatus     rc=1 leaks=[] key_sent=5  "... unrecognized error status (5 dates)"
timeout-list       rc=1 leaks=[] key_sent=1  "... ReadTimeout (1 dates)"
timeout-doc        rc=1 leaks=[] key_sent=1  "EDINET document download for S100ANN1 failed: ReadTimeout"
badcert-doc        rc=1 leaks=[] key_sent=0  "EDINET document download for S100ANN1 failed: SSLError"
partial-500        rc=0 leaks=[] key_sent=5  count 2, scan_failures {"failed_dates": 3, "causes": {"HTTP 500": 3}}
ratelimit-midscan  rc=0 leaks=[] key_sent=3  count 1, scan_failures {"failed_dates": 3, "causes": {"HTTP 429 ...": 3}}
summary-doc-500    rc=0 leaks=[] key_sent=7  filing details kept, nested error "... HTTP 500"
```

- Control: the same check found the key at the base commit, so it can detect a leak:

```text
BASE-control-500      leaks=['stderr'] and {"count": 0}: the outage looked like "no filings"
BASE-control-doc500   leaks=['stderr'] with a traceback
BASE-pack-doc500      leaks=['stdout']: the key was inside the saved pack JSON
```

- Direct connection refusal and DNS failure (no proxy, `127.0.0.1:1` and
  `no-such-host.invalid`), full Python traceback inspected: base leaked in 4 of 4;
  head leaked in 0 of 4, with no chained exception and the cause `ConnectionError`.
- Japan pack: 12 `memo-fetch` runs over 365 days (11 failures, 1 success), no
  leak in any. Outcomes included `HTTP 500 (365 dates)`, the 401 message,
  363 dates not searched after a rate limit, 183 failed dates with both filings
  kept, nested download errors, `ProxyError (365 dates)` and
  `client timeout after 10s`. The pack status was `partial` in every run,
  including the successful one, because the stub blocked Yahoo and TDnet.
- Evidence: captured output above; `test_edinet_key_redaction.py` passed.

## 2. MACD、RSI 與 ATR 的數值符合標準算法，並與獨立計算的參考值一致。

- How I tried it: ran `ta_compute.py` on 30 generated series (35 to 900 bars,
  prices from 0.8 to 1200) and on two real KO series, the full two years and the
  last 40 bars. KO was fetched with the skill's own `fetch_daily.py` (only the
  ticker was sent). Reference: my own rational-arithmetic calculation (40 decimal
  places) of the standard definitions, plus TA-Lib.
- What came back:

```text
series=32 worst |shipped-exact|=4.98e-05 signal mismatches=0 worst |shipped-TA-Lib| RSI/ATR=4.77e-05

KO, 501 bars, 2024-12-26..2026-12-24
  shipped  rsi 48.4967  macd -0.4392  signal -0.2598  hist -0.1793  atr 1.4454
  exact    rsi 48.4967  macd -0.4392  signal -0.2598  hist -0.1793  atr 1.4454
  TA-Lib   rsi 48.4967  macd -0.4392  signal -0.2598  hist -0.1793  atr 1.4454
  base     rsi 48.4967  macd  0.7225  signal  1.4158  hist -0.6934  atr 1.4454
KO, last 40 bars
  shipped  rsi 50.0740  macd -0.6984  signal -0.6271  hist -0.0713  atr 1.4665
  exact    rsi 50.0740  macd -0.6984  signal -0.6271  hist -0.0713  atr 1.4665
  TA-Lib   rsi 50.0740  macd -0.6767  signal -0.5712  hist -0.1055  atr 1.4665
  base     rsi 53.0544  macd -0.0127  signal  0.4426  hist -0.4553  atr 1.4832
```

- Output is rounded to 4 decimals, so 5e-05 is the largest rounding difference.
- TA-Lib's MACD differs on short histories because it starts the 12-day average
  at a later bar. The shipped version seeds each average with its own first
  n values, as the spec states. In the printed samples the two agreed to 4
  decimals at 120 bars or more and differed at 60 bars or fewer.
- Evidence: captured output above; `test_technical_analysis_indicators.py` passed.

## 3. 最近的資料有缺漏、含有無效數字或筆數不足時，受影響的技術指標標為無法取得並說明原因，不輸出過期數值或買賣訊號；輸出一律是有效的 JSON。

- How I tried it: 260-bar series edited one case at a time, piped to
  `ta_compute.py`; the parser rejected `NaN` and `Infinity`.
- What came back: every output parsed as strict JSON; no traceback.

| input | result |
|---|---|
| latest close null, absent, `"NaN"`, `"abc"`, `""`, true, 0, 0.0, `"0"`, NaN, Infinity, -Infinity, `[]`, 10^400 | `close` and all indicators null, all signals `n/a`, a reason for each |
| latest close null with `latest_close` supplied | same; the supplied value is not used |
| latest high null, or low 0 | only ATR null, with a reason |
| gap 10 bars back | all indicators unavailable |
| gap 30 bars back | RSI, Bollinger, ATR, SMA-20 reported; MACD, SMA-50, SMA-200 unavailable |
| gap 60 bars back | only SMA-200 unavailable |
| history of 14/15, 19/20, 34/35, 199/200 bars | each indicator appears exactly at its documented minimum |
| flat prices | RSI null, "the price did not move"; MACD `bearish`, `above_upper` |
| steadily rising prices | RSI 100; MACD line equals signal, reported `bearish` |
| overflow-size prices | all null, "the result is not a finite number" |
| invalid separate `latest_close` | last bar's close used, with a warning |
| rows newest first | computed for the oldest day, no warning; visible in `as_of` |
| no rows; `history` not a list; top level not an object; not JSON; truncated; empty; nested 200,000 deep | JSON `error`, no traceback |

```text
gap 30 back: rsi=59.4789 macd=None bb=38.4748 atr=1.0138 sma=[38.4748, None, None]
  warn: macd unavailable: rows_consumed=30 < 35 (only bars after the latest missing or invalid close count)
```

- Evidence: captured output above; `test_ta_compute_short_history_unavailable.py` passed.

## 4. 資料完整時，布林通道與移動平均的數值維持不變；其他財務技能維持原有行為，套件測試全數通過，版本在所有記錄位置一致更新。

- Bollinger and moving averages, head against base on complete data. The bands
  (upper, mid, lower) and SMA-20/50/200 were identical in all 152 command-line
  comparisons and in 7,500 further generated series of 205 bars.
- `pct_b` (%B), in the same `bollinger` output, is not identical. Head computes
  it and the signals from unrounded values; base used rounded ones.

```text
price 100-1000 : series=1500 band/average differences=0 %B differences=5    max=0.0001 signal differences=0
price 10-100   : series=1500 band/average differences=0 %B differences=53   max=0.0001 signal differences=1
price 1-10     : series=1500 band/average differences=0 %B differences=491  max=0.0006 signal differences=0
price 0.1-1    : series=1500 band/average differences=0 %B differences=1379 max=0.0084 signal differences=3
price 0.005-0.1: series=1500 band/average differences=0 %B differences=1482 max=0.1543 signal differences=90
```

  Head was at least as close as base to the exact %B in every differing series.
  Example signal change: `bb_signal` from `above_upper` to `upper_half`. Commit 5b473b4 describes
  the change; at cdd153d `docs/migration.md` said only that Bollinger Bands and
  moving averages were unchanged (corrected in 33bcf37, see the re-run). The
  verdict is `partly` because %B is a Bollinger value and it changed.
- Other finance skills, same input to base and head, timestamps masked:
  identical output for DCF (3 inputs), comps, portfolio, screener, xval and
  macro-regime (US and TW), and for the technical-analysis outlook report on real
  KO prices. EDINET success output and its progress lines also matched base. At
  cdd153d the diff touched only `edinet_client.py` and the technical-analysis
  skill among shipped skills; 77a187a added `pack_jp.py` (see that re-run).
- Versions: 3.3.1 in `package.json`, both `plugin.json` files, the root
  marketplace entry, the root README, the finance README and `docs/migration.md`.
  The finance plugin has no changelog.
- Suite: the complete package suite passed at cdd153d (`package-tests` exit 0),
  run by Build and reported to me; I did not run it. Command in the README:
  `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.
  I ran only the seven test files covering this change: `120 passed in 7.15s`.

## 流程：日本財報資料

Listed as 5 in the re-runs at 33bcf37 and 77a187a.

| case | what came back |
|---|---|
| success | same result as base, timestamps aside |
| in progress | same progress lines as base, no key |
| empty | `count` 0, same as base |
| server error | `list-500`, `doc-500` in section 1 |
| some dates failed | `partial-500`: 2 filings kept, 3 failed dates with cause |
| one report cannot be downloaded | `summary-doc-500`: details kept, nested error |
| rate limit reached | `ratelimit-midscan`: partial result; `list-429`: error when nothing was searched |
| rejected key | `list-401`: names the setting, not its value |
| connection failure | `ReadTimeout`, `ConnectionError`, `ProxyError`, `SSLError` |

Known limitations, tried where possible:

- All matching filings without a submission time: base and head both stop with
  `AttributeError: 'NoneType' object has no attribute 'split'`; no key in it.
- ZIP without CSV: a clear error, nothing cached, downloaded again on the next run.
- Bodies cached by the base version and then read by head: a listing holding an
  EDINET error, a listing holding a bare JSON list and a document holding an
  error body were all fetched again successfully. The disclosed case of a broken
  listing showing as a failed date for up to a day was not reproduced.

## 流程：技術指標

Listed as 6 in the re-runs at 33bcf37 and 77a187a.

All eight cases are in sections 2 and 3: success (KO, no warnings), recent gap,
older gap, too short, no movement, invalid summary price, malformed, empty.

## Not tested

- The live EDINET service with a real key.
- A copy installed from the marketplace.

## Re-run on 2026-12-26, at 33bcf37

New clone at `33bcf37688aafb6c9baf02ea79d66ef64d03cc55`, with new caches.
`git diff --stat cdd153d HEAD`: `docs/migration.md | 2 +-`, one file, one
paragraph. No shipped file changed.

- Setup check: `edinet_client.py` and `ta_compute.py` ran from the new clone, and
  a stubbed filing summary returned the expected figures.
- 1, 2, 3, 5, 6: carried over — the diff changes no script, skill text or test.
- 4: re-tested — bands, averages, %B, other skills, versions and related tests.
  - 152 command-line comparisons: bands and averages identical to base.
  - 15,000 generated series of 205 bars (two random seeds of 7,500):
    band and average differences 0. %B and signals, 1,500 series per row and seed:

```text
price           seed 3: max %B / signal changes    seed 99: max %B / signal changes
100-1000        0.0001 / 0                         0.0001 / 0
10-100          0.0001 / 1                         0.0001 / 0
1-10            0.0006 / 0                         0.0007 / 0
0.1-1           0.0084 / 3                         0.0075 / 8
0.005-0.1       0.1543 / 90                        0.1593 / 83
```

  - DCF, comps, portfolio, screener, xval, macro-regime and the outlook report:
    identical to base. 3.3.1 in every version location.
  - The same seven test files: `120 passed in 5.77s`.
- **Complete suite:** passed at 33bcf37 (`package-tests` exit 0, 2026-12-26). Run and recorded by the main agent after this re-run section was written, not by the acceptance tester.
- New release paragraph against measured behaviour: no mismatch.
  - Its figures (0.0001 and 1 of 3,000 at 10 and above; 0.15 and 90 of 1,500
    below 0.1) are the seed 3 sample. They are sample maxima, not limits: seed 99
    reached 0.1593, and the implementer reported 0.0002 (10 and above) and 0.39
    (0.01-0.1) from separate runs that I did not repeat. The paragraph says that
    other prices can show larger changes.
  - Rejected key: the search stops with exit 1 and no key in the output, for a
    rejection on the first date, after two dates, and inside HTTP 200. Filings
    found before the rejection are not returned.
  - Partial failure: 2 filings kept, 3 failed dates with the cause.
  - Zero price, invalid recent row and a day with no row: as in section 3.

## Re-run on 2026-12-26, at 77a187a

New clone at `77a187aff6821f16ca7feff80d5051c6d39506e3`, new caches.
`git diff 33bcf37 HEAD`: among scripts only `pack_jp.py` changed. `edinet_client.py`,
`ta_compute.py`, `ta_client.py`, `pack.py`, the other markets' packs and
`yfinance_client.py` are unchanged since cdd153d.

- Setup check: the documented `uv run` and `python3` commands ran from the new clone.
- 2, 3, 6: carried over — no indicator script changed. The new sentences in the
  technical-analysis guide were checked against the shipped command: 21 of 21
  checks matched (flat prices, ties, exact 30/70 and band boundaries, `as_of`
  cases, null values without a warning, `ta_client.py` printing nothing).
- 1: re-tested.
  - The 66 `edinet_client.py` runs of section 1 and the 4 forced tracebacks were
    repeated: no key in any output, traceback or file. The base control still leaked.
  - Japan pack, `pack.py --ticker 7203 --pack memo-fetch`. Yahoo and TDnet
    succeeded through the local stub, so EDINET alone decided the status. EDINET
    was never contacted. No leak and no traceback in any of the 16 scenarios:

| scenario | 33bcf37 | 77a187a | sections named at 77a187a |
|---|---|---|---|
| complete | ok, exit 0 | ok, exit 0 | none |
| complete, no filings | ok, exit 0 | ok, exit 0 | none |
| some dates fail, filings found | ok, exit 0 | partial, exit 2 | `fundamentals`, `material_events` |
| some dates fail, no filings found | ok, exit 0 | partial, exit 2 | `fundamentals`, `material_events` |
| only dates older than 200 days fail | ok, exit 0 | partial, exit 2 | `fundamentals` |
| one date fails once, then recovers | ok, exit 0 | partial, exit 2 | `fundamentals` |
| annual download fails | ok, exit 0 | partial, exit 2 | `fundamentals` |
| quarterly download fails | ok, exit 0 | partial, exit 2 | `fundamentals` |
| both downloads fail (error in HTTP 200) | ok, exit 0 | partial, exit 2 | `fundamentals` |
| 429 after 2 dates | ok, exit 0 | partial, exit 2 | `fundamentals`, `material_events` |
| 429 after 5 dates | ok, exit 0 | partial, exit 2 | `fundamentals`, `material_events` |
| 429 on the first date | partial, exit 2 | partial, exit 2 | `fundamentals`, `material_events` |
| every date fails (500) | partial, exit 2 | partial, exit 2 | `fundamentals`, `material_events` |
| key rejected on the first date | partial, exit 2 | partial, exit 2 | `fundamentals`, `material_events` |
| key rejected mid-scan (in HTTP 200) | partial, exit 2 | partial, exit 2 | `fundamentals`, `material_events` |
| company code list fails | partial, exit 2 | partial, exit 2 | `fundamentals`, `material_events` |

```text
head-partial-without-filings: exit=2 status=partial leaks=[] key_sent=369
  fundamentals._status: partial | scan_failures {"failed_dates": 4, "causes": {"HTTP 500": 4}}, latest_annual null, latest_quarterly null
  material_events: _status partial, count 0, scan_failures {"failed_dates": 4, "causes": {"HTTP 500": 4}}
head-429-after5: exit=2 status=partial leaks=[] key_sent=9 doc_requests=2
```

  - The cause was visible in every failing scenario. All 16 outputs validated
    against the shipped Japan schema.
  - Seven of these scenarios first ran against a mistake in my stub (it answered
    the code-list request with a document). I fixed the stub and repeated them;
    the table shows the corrected runs.
  - After a 429 the summary sent two more download requests in `429 after 5
    dates` (one in `429 after 2 dates`), and the separate material-events lookup
    sent one more list request.
- 4: re-tested.
  - 7,500 generated series: bands and averages identical to base; %B and signal
    figures as in the seed 3 table above. The %B difference was awaiting
    the user's decision at that time; see the re-run at 52032b5 for the answer.
  - Other packs, 33bcf37 against 77a187a: exit code and status block identical for
    `snapshot` and `comps-multiples` of AAPL, 2330.TW, 005930.KS, 600519.SS and
    7203, and for the Japan pack without a key. The 2330.TW snapshot was `partial`
    in both because the stub refused the Taiwan sources; the pack without a key
    was `partial` in both because the stub served no financial statements.
  - DCF, comps, portfolio, screener, xval, macro-regime and the outlook report:
    identical to base.
  - Versions: 3.3.1 in every location listed in section 4.
  - Documentation: the new `partial` sentences in the migration entry, the
    data-markets guide, the Japan reference and the schema match the table. The
    roadmap says PR #61 was merged on 2026-12-26; GitHub shows the same.
  - Related tests run by me (ten files): `191 passed, 7 skipped`; the seven
    skipped ones need network access.
  - **Complete suite:** passed at 77a187a (`package-tests` exit 0), and both kept
    adversarial test files passed (23 and 40). Run by the main agent and reported
    to me; I did not run them.
- 5: re-tested — success, no filings, server error, some dates failed, failed
  download, rate limit and rejected key in the table; progress lines identical to
  base; connection failures `ReadTimeout`, `ConnectionError`, `ProxyError` and
  `SSLError` in the repeated client runs.

## Re-run on 2026-12-27, at 52032b5

New clone at `52032b5fb7dccb87a4f4ad5cff8d933fd620ddca`. Downloaded packages were
reused from the previous run's package cache; the EDINET, Yahoo and TDnet caches
were new. `git diff --stat 77a187a HEAD` lists only this report, this evidence
file, `attestation.json` and `spec.md`. Nothing under `obsidian/`,
`obsidian-finance/` or `.claude-plugin/`, and neither the README nor
`docs/migration.md`, changed. In `spec.md`, REQ-4 now excepts %B and the signals,
one `user-decided` bullet was added, the flat-price bullet now says "bands", and
the `confirmed-behavior` line was updated. The intent's wording is unchanged.

- Setup check: from the new clone, a stubbed filing summary returned the expected
  figures (exit 0), and a stubbed HTTP 500 gave `EDINET filing list failed for all
  2 dates: HTTP 500 (2 dates)` (exit 1). No key in any output or file.
- 1, 2, 3 and both 流程 rows: carried over — no shipped file changed since 77a187a,
  and the diff leaves REQ-1, REQ-2, REQ-3 and the UI flows unchanged.
- 4: re-tested against the intent's wording, compared with the base commit.
  - Bands and averages: identical to base in 152 command-line comparisons and in
    15,000 generated series (seeds 3 and 99).
  - %B and signals: the same figures as the two-seed table in the re-run at
    33bcf37. At seed 3, 1 of 3,000 series at prices of 10 and above and 90 of
    1,500 below 0.1 changed a signal, which matches the figures in the new spec
    bullet. Head was at least as close as base to the exact %B in every differing
    series.
  - DCF, comps, portfolio, screener, xval, macro-regime (US and TW) and the
    outlook report on real KO prices: identical to base.
  - Other packs against base: exit code and status block identical for `snapshot`
    and `comps-multiples` of AAPL, 2330.TW, 005930.KS, 600519.SS and 7203, and for
    the Japan pack without a key. The 2330.TW snapshot and the pack without a key
    were `partial` in both, for the stub reasons given in the previous re-run.
  - Versions: 3.3.1 in every location listed in section 4.
  - Related tests run by me (ten files): `191 passed, 7 skipped`; the seven
    skipped ones need network access.
  - **Complete suite:** passed at 52032b5, and both adversarial test files passed
    (23 and 40). Run by the main agent and reported to me; I did not run them.
  - Verdict: still `partly`. The intent says the Bollinger values stay unchanged,
    and %B is one of them. The behaviour does meet the amended REQ-4.
- User's answer on %B: the main agent reported that it offered "accept and merge"
  (exception written into the spec first) or "reject", and that kouko replied
  「合併吧」 on 2026-12-27 (Asia/Taipei). I did not see that exchange myself.
  `spec.md` records the decision as `user-decided`.
