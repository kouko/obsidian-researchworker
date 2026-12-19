# Search beyond filings before concluding

Read this standard before stating conclusions in a company quarter or an
industry study, together with the skill's methods and the
[report reading standard](report-writing.md). It repairs an observed failure:
a research run stopped searching after fetching filings, so its reports were
shallow and deferred the decision. It is an authoring standard, not a new data
or save contract; cutoff, source-retention and continuation rules of each
skill still apply.

## Company quarter

Before stating conclusions for a US or Taiwan company quarter, search the web
for information published on or before the cutoff beyond the issuer's filings.
Cover at least these categories:

- earnings-call content: transcript, slides or recording for the quarter;
- analyst expectations: consensus, estimate revisions and rating changes as
  reported;
- peer or competitor news and results for the same period;
- upstream and downstream supply-chain news: suppliers, customers, capacity;
- relevant news and policy events, such as export rules and regulation.

Use each item found in the analysis it bears on, such as expectations in the
forecast, peers in industry and competition, or policy in risk. Searching
without using what was found does not meet this standard.

## Industry study

Before stating conclusions for an industry quarter, search for an industry data
series, leading-company guidance and outlooks, upstream capacity, demand-side
capital expenditure, and relevant policy and news. Draw on several of these
source types rather than a single month of data.

When an industry study is started from a company quarter, select the calendar
quarter that overlaps the issuer's fiscal quarter most and whose data are
complete by the cutoff; it uses the company quarter's cutoff, not the
industry skill's default cutoff. Example: NVDA FY2025Q4 with cutoff 2025-03-12 selects
calendar 2024Q4. A user-named industry quarter takes precedence. A
company-triggered industry study meets the same search scope and depth as a
standalone industry study; it is not a lighter prerequisite pass.

## Dates and the cutoff

Cite every used item with its URL and actual publication date. Verify the date
of each page before use; a search result snippet or crawl date is not a
publication date. Anything published after the cutoff is excluded from that
quarter's analysis and forecast. A later-dated page about an earlier event is
also excluded unless a dated original shows the content was public by the
cutoff; cite that original instead.

## Kinds of evidence

News, analyst reports and management statements are distinguished from
original documents. Report them as what a named party said or reported, with
the date. They are not independent verification of issuer figures or of each
other; several articles repeating one statement remain one source.

## Data sources

Known data types live in authoritative sources. Before declaring a gap for
a data type this table lists, the search must have consulted that type's
listed primary source and checked whether the data should already be
published by the cutoff. A gap row for a listed type without consulting its
listed source does not meet the standard.

A schedule cell carries the source's own published rule; where the source
does not state one, the cell says so instead of giving a date.

**US stocks:**

| Data type | Primary source | Publication schedule |
| --- | --- | --- |
| short interest | FINRA consolidated equity short interest, the cdn.finra.org biweekly file | 7th business day after the reporting settlement date |
| options data | listed options chains from OCC-listed exchanges, as shown on public quote sites | intraday and real-time, as of the trading session; no predictable schedule |
| exchange statistics | the exchange or the consolidated tape provider | varies by exchange; verify the exchange's own rule |
| issuer filings | SEC EDGAR (official filings) | by SEC rules: 10-K within 60 days of fiscal year end and 10-Q within 40 days of quarter end for large accelerated filers; Form 4 within 2 business days |
| insider transactions | SEC EDGAR Form 4 | within 2 business days of the transaction |
| institutional holdings | SEC EDGAR 13F quarterly filings; 13D/G amendments | 13F within 45 days after quarter end; for 13D/G, verify the filing's own schedule |
| futures positioning | CFTC Commitments of Traders | published Fridays for the previous Tuesday |
| buyback authorizations | issuer press releases and 10-Q/10-K disclosures | none fixed; disclosed when announced |
| core macro series | FRED, BLS, BEA and Census releases | each series' own agency calendar; cite the agency's calendar, not a memorized day |
| earnings-call transcripts | the issuer's investor-relations page and SEC 8-K exhibits | event-driven; published around the earnings call, no fixed schedule |
| corporate-bond trade data | FINRA TRACE (the Trade Reporting and Compliance Engine) | reported as soon as practicable under FINRA Rule 6730; some categories carry delays, verify the rule's own wording |
| government contract awards | USAspending.gov | contract data refreshed daily; financial-assistance data monthly |
| options-sentiment indices | CBOE (VIX index and put/call ratio data) | published daily after market close |

**Taiwan stocks:**

| Data type | Primary source | Publication schedule |
| --- | --- | --- |
| material information (重大訊息) | TWSE 公開資訊觀測站 (mops.twse.com.tw) | real-time as disclosed |
| monthly revenue (月營收) | TWSE 公開資訊觀測站 | by the 10th day of the following month |
| financial-report schedule (財報時程) | TWSE 公開資訊觀測站 | quarterly within 45 days after quarter end; annual within 75 days after year end |
| short selling (融券餘額) | TWSE 公開資訊觀測站 daily files | published daily; verify the site's own wording for the day lag |
| options data | Taifex (期交所) daily market data | after session close |
| foreign-investor net trading (外資買賣超) | TWSE daily trading data | after session close |

**Japan stocks:**

| Data type | Primary source | Publication schedule |
| --- | --- | --- |
| timely corporate disclosures (適時開示) | TDnet, operated by the Tokyo Stock Exchange | disclosed when the issuer files; no fixed legal time |
| securities reports (有価証券報告書) | EDINET (Financial Services Agency) | within 3 months after fiscal year end for domestic issuers (Financial Instruments and Exchange Act art. 24) |
| large-shareholder reports (大量保有報告書) | EDINET | initial report within 5 days excluding Sundays and specified holidays, change reports the same (Financial Instruments and Exchange Act arts. 27-23/27-25) |
| short-selling balances (空売り残高) | FIA, the known aggregator for Japan short-interest data | verify the source's own rule |
| investor-type trading (投資部門別売買動向) | JPX market statistics (投資部門別売買状況) | weekly; posted the 4th business day after the data week (usually Thursday) |
| buyback disclosures (自己株式の取得状況) | TDnet | disclosed upon each acquisition; no fixed schedule |

The table grows as research encounters new authoritative sources; an entry
added during a run must follow the same verification rule.

## Gaps

A category or fact may be listed as a gap only together with the sources or
queries actually searched and what remains missing.
Never write a gap without a search record. For example: "Consensus revenue for the quarter: searched
'NVDA Q4 FY2025 consensus revenue' and two news sites; found only post-cutoff
pages; pre-cutoff consensus remains missing."

There is no fixed number of searches or sources. A quota can be met without
depth; the search record behind each gap is the observable proof of effort.

A row that names only the missing fact and where to look next, without
naming the sources or queries actually searched, is not a gap row. A source
that refused access — an error, paywall or login requirement — is recorded
as blocked, with what was attempted; blocked is not the same as missing, and
a blocked source is followed up with dated republications or archived
snapshots when available.

Before stating conclusions, re-read every gap row once; a row without a
search record gets one added by searching, not by editing the row; the pass
runs once per report.

## Searching for numbers

For a known data type, prefer fetching the primary source directly over
relying on search results. Use dated archive snapshots (such as
web.archive.org captures) to establish what was available by the cutoff, and
distinguish "data as of" from "page published". Never take a number from a
search-engine AI summary; a number is used only from a directly fetched
primary source, a dated original document, or an archived snapshot of one.

## Vault clues

When a company or industry study runs, search `investing/research/` and the
finance-related summary folders under `references/`, at least finance, economy
and watch_later, whether or not those folders exist, as well as the web; a
search that finds nothing is still recorded. Treat what they contain as leads
pointing to original documents, not as evidence. Cite a vault-note claim only
when it carries the URL and publication date of the original document the lead
points to, and the agent has re-verified the claim against that original
document. Summary text is never cited as evidence.

## Public sources only

Use publicly reachable sources. Paid or login-only material is out of scope;
when it is the only place a fact appears, record a gap with the search record.
