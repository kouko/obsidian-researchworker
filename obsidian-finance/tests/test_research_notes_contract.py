"""Contract for research saved as plain Obsidian notes."""
from pathlib import Path
import re

import pytest

from test_research_paths_contract import affirmative_instruction
from test_tw_equity_workflow import affirms

# concern: a note falsely says "not saved" about an oversized original already in the vault
# concern: asking only the main question gets a limited note without horizon conclusions
# Guards against: the shared convention letting machine data into notes, losing
# user edits, guessing unclear forecasts, or dropping source dates and cutoffs.

FINANCE = Path(__file__).resolve().parents[1]
CONVENTION = FINANCE / 'references/research-notes.md'
US = FINANCE / 'skills/us-equity-research'
US_MEMO_FILES = {'equity-memo-workflow.md', 'phase4-seed-contract.md', 'vault-frontmatter.md',
                 'claude-code-tools.md', 'codex-tools.md'}
# Everything the quarterly flow loads, without the separate memo workflow.
US_QUARTERLY_FILES = [US / 'SKILL.md', US / 'README.md',
                      *sorted(p for p in (US / 'references').glob('*.md') if p.name not in US_MEMO_FILES)]


def instructs(path, literal, *verbs):
    """True when the file affirmatively gives this instruction, ignoring line wraps."""
    return affirmative_instruction(' '.join(path.read_text().split()), literal, verbs)


def skeleton():
    notes = re.findall(r'^````markdown\n(.*?)^````$', CONVENTION.read_text(), re.M | re.S)
    assert len(notes) == 1, 'expected one quarter note skeleton'
    return notes[0]


def machine_blocks(note):
    """Languages of fenced blocks other than Mermaid, which Obsidian draws."""
    return [lang for lang in re.findall(r'^```(.*)\n(?:.*\n)*?```$', note, re.M)
            if lang.strip() != 'mermaid']


# --- W0-01: shared convention

def test_skeleton_plain():
    properties = skeleton().split('---\n')[1].splitlines()
    assert all(re.fullmatch(r'[a-z_]+: [^\[{|>]+', line) for line in properties)
    assert [line.split(':')[0] for line in properties] == [
        'title', 'type', 'ticker', 'quarter', 'as_of', 'status', 'updated']


def test_skeleton_machine_block():
    assert machine_blocks('text\n```json\n{}\n```\n```mermaid\nA-->B\n```\n') == ['json']
    assert not machine_blocks(skeleton())
    assert instructs(CONVENTION, 'JSON and other machine data out of every note', 'keep')


def test_quarter_note_skeleton():
    # Guards against: a quarter split over several notes, or sections a later
    # session cannot find because their order or headings vary.
    assert re.findall(r'^## (.*)$', skeleton(), re.M) == [
        'Conclusion', 'Contents', 'Open items', 'Company profile', 'Prior forecasts against actuals',
        'Financial analysis', 'Operating analysis', 'Industry and competition', 'Forecast',
        'Valuation and risk', 'Technical analysis', 'Investment synthesis',
        'Method and limitations', 'Previous quarter', 'Sources']
    assert instructs(CONVENTION, '`Size and market share`, `Supply chain`, `Companies`, `Outlook`',
                     'between the prior forecasts and `method and limitations', 'industry note', 'uses')
    # Guards against: a contents list that is missing, or that names sections the note lacks.
    assert '\n## Contents\n- [[#<heading>|<heading>]]\n' in skeleton()
    assert instructs(CONVENTION, 'every section below it that the note already has, in order', 'contents', 'list')
    # Guards against: a note silent on what was searched, or repeating its open items there.
    assert '\n## Method and limitations\n<what was searched and checked, what was not found, and the likely ' \
           'bias of the sources>\n' in skeleton()
    assert instructs(CONVENTION, 'to Open items for individual gaps instead of repeating them', 'refer')
    text = CONVENTION.read_text()
    assert '`<YYYYQq> <ticker> <company>.md`' in text and '`<YYYYQq> <market name>.md`' in text
    assert instructs(CONVENTION, '`[[data/<YYYYQq>/<file>]]`', 'link')


# Phrases only the one-note-per-role layout used. `overview` and `cycles/` stay
# allowed: reading quarters saved in that layout still needs them.
RETIRED_WORDING = (
    r'(?:0[0-6]|99) (?:Research Overview|Financial Analysis|Operating Analysis|Industry and Competition'
    r'|Forward Forecast|Valuation and Risk|Technical Analysis|Investment Synthesis'
    r'|季度研究總覽|財務分析|營運分析|產業與競爭|預測|估值與風險|技術分析|投資綜合結論)'
    r'|[Rr]ole filename|角色檔名|(?:each|every) analysis role|Notes in this quarter'
    r"|`companies/`|(?:the|quarter's) overview's Open items"
    r'|fiscal-quarter overview|the overview last|companies/<YYYYQq>'
    r'|seven reports|quarterly overview|note per topic')


@pytest.mark.parametrize('path', [
    'obsidian-finance/references/research-notes.md',
    'obsidian-finance/references/report-writing.md',
    'obsidian-finance/references/research-paths.md',
    'obsidian/references/research-paths.md',
    *(p.relative_to(FINANCE.parent).as_posix() for p in US_QUARTERLY_FILES),
    'obsidian-finance/skills/tw-equity-research/SKILL.md',
    'obsidian-finance/skills/tw-equity-research/references/analysis-framework.md',
    'obsidian-finance/skills/tw-equity-research/references/financial-analysis.md',
    'obsidian-finance/skills/tw-equity-research/references/synthesis.md',
    'obsidian-finance/skills/tw-equity-research/references/valuation-and-risk-template.md',
    'obsidian-finance/skills/industry-research/SKILL.md',
])
def test_retired_note_wording_absent(path):
    # Guards against: a current instruction still asking for one note per role.
    text = ' '.join((FINANCE.parent / path).read_text().split())
    assert not re.findall(RETIRED_WORDING, text)


def test_profile_once():
    assert instructs(CONVENTION, 'one profile, one source list and one list of open items', 'keep')
    assert instructs(FINANCE / 'references/report-writing.md', 'once per note', 'introduce', 'background')


def test_chinese_units():
    assert instructs(CONVENTION, 'in 億 or 兆 with the currency', 'in a chinese note', 'state', 'aggregate')
    assert instructs(CONVENTION, 'figures given in 十億, 百萬 or 千元', 'convert')
    assert instructs(CONVENTION, 'differences from the unrounded values', 'compute')
    assert instructs(CONVENTION, 'existing text in those units as it is unless it changes that passage', 'an update leaves')
    assert instructs(CONVENTION, 'its forecast to the 億 or 兆 unit of the actual', 'copying a prior forecast row', 'convert')


def test_per_share_unit():
    assert instructs(CONVENTION, "in the currency's basic unit", 'per-share', 'keep')


def test_both_locations():
    # Guards against: a saved quarter in either layout being researched again.
    assert instructs(CONVENTION, '`<YYYYQq> *.md` directly in the company or study folder', 'look')
    assert instructs(CONVENTION, '`cycles/<YYYYQq>/` for a company or `<YYYYQq>/` for an industry', 'look')


def test_unrelated_note():
    # Guards against: a user's own note with a quarter in its name counting as research.
    assert instructs(CONVENTION, 'matching `quarter` and `ticker` or `market`', 'only when', 'type: research')
    assert instructs(CONVENTION, 'the user before writing', 'already has the filename you need', 'ask')


def test_edits_preserved():
    assert instructs(CONVENTION, 'keep the text the user edited or added', 'edit only the affected passages')
    update = CONVENTION.read_text().split('3. **Keep the user\'s edits.**')[1].split('4. **Unfinished quarters.**')[0]
    assert affirmative_instruction(' '.join(update.split()), 'existing quotations unless the user asks to change them', ('keep',))
    assert instructs(CONVENTION, 'immediately before each write', 'read')
    assert instructs(CONVENTION, 'main conversation writes the note', 'only')


def test_marker_remaining():
    # Guards against: an interrupted run passing for a finished quarter.
    marker = '`- [ ] Update in progress: <sections still to do>`'
    assert instructs(CONVENTION, marker, 'creating', 'more than one section', 'partial', 'add')
    # Guards against: the check running on an unfinished note, or after the note already counts as saved.
    assert re.search(r"Write the conclusion last, replacing the box's unfinished text[^.]*, and run the "
                     r'\[reader check\]\(#reader-check\)\. Then remove the marker', ' '.join(CONVENTION.read_text().split()))
    assert instructs(CONVENTION, 'is unfinished while it holds the marker', 'a quarter')
    assert instructs(CONVENTION, 'when it has notes but no overview', 'earlier-layout quarter', 'unfinished')
    assert instructs(CONVENTION, 'before the requested quarters, even when zero quarters count as saved',
                     'finish', 'earlier unfinished quarter')
    assert instructs(CONVENTION, 'finish an unfinished quarter at the one in its `as_of`, or for an earlier-layout '
                     'quarter lacking `as_of` at the one its notes state', 'unless the user gives another cutoff')
    # Guards against: one write at the end losing everything when interrupted, or
    # empty headings passing for saved sections.
    assert instructs(CONVENTION, 'the summary box holding the research question and saying that the research is not '
                     'finished, the contents, the marker and the previous-quarter section',
                     'read only what identifies the quarter and cutoff, and create the note')
    assert instructs(CONVENTION, 'optional, not mandatory', 'in stages or as a whole once ready')
    # Guards against: a stopped note whose marker or contents ignore the sections it already has.
    assert instructs(CONVENTION, 'update the contents and marker to match', 'whenever you save a stage')
    assert instructs(CONVENTION, 'each section still to do by name in the marker', 'list')
    # Guards against: a skill reading its sources before the note exists.
    assert instructs(INDUSTRY, 'before opening any source', 'read only', 'study, quarter and cutoff', 'create the note')
    # Guards against: a historical quarter saved with a guessed cutoff, or over a file already there.
    assert instructs(CONVENTION, 'look up that date alone first, and ask the user when it cannot be verified',
                     'default cutoff depends on a release date')
    assert instructs(US / 'SKILL.md', 'that fact alone', 'historical quarter lacks a cutoff', 'release date is unknown', 'look up')
    assert instructs(US / 'SKILL.md', 'and create the note after the answer', 'ask the user for the cutoff')
    assert instructs(US / 'SKILL.md', '[both places](../../references/research-notes.md#finding-saved-quarters)', 'check')
    assert affirms((TW / 'SKILL.md').read_text(), '只查這一項', ('先查財報發布日',))
    assert affirms((TW / 'SKILL.md').read_text(), '請使用者提供截至時間，得到答覆後再建立筆記', ('查證失敗時',))
    us, tw = (US / 'SKILL.md').read_text(), (TW / 'SKILL.md').read_text()
    assert instructs(US / 'SKILL.md', 'identifies the company, quarter and cutoff', 'read only')
    assert instructs(US / 'SKILL.md', 'only once it is on disk', 'open the sources')
    assert us.index('Create the note') < us.index('Read the rest') < us.index('## 1.')
    assert tw.index('只讀能確定公司、季度與截至時間的資料') < tw.index('建立筆記') < tw.index('才載入其他參考文件並打開來源') < tw.index('再讀其餘資料') < tw.index('## 確定')
    assert instructs(CONVENTION, 'heading, and its line in the contents, only when its content is ready', 'add',
                     'other section')
    assert instructs(CONVENTION, 'then its source entries, then the section', 'originals and data files first')
    assert instructs(CONVENTION, 'that every citation has its source entry', 'read back', 'check')


def test_open_items_second():
    assert re.search(r'^## Contents\n(?:(?!##).*\n)*## Open items\n- \[ \] <what is missing, '
                     r'where it was searched, and which conclusion waits for it or has lower confidence '
                     r'because of it, or that none does>$', skeleton(), re.M)
    # Guards against: a requested conclusion that waits for evidence passing for a detail
    # in an industry or limited note.
    assert instructs(CONVENTION, 'names a conclusion on a requested topic that waits for evidence, '
                     'including evidence published only after the cutoff', 'any other note', 'set `partial', 'open item')
    assert instructs(CONVENTION, 'leave every requested conclusion answered', 'set `complete', 'only when')


# --- One investment judgment for full company notes

def conclusion_form():
    return re.search(r'^## Conclusion\n(.*?)\n\n## Contents$', skeleton(), re.M | re.S)[1].splitlines()


def test_main_question_fixed():
    # Guards against: each quarter answering a different question, or an undated price.
    assert instructs(CONVENTION, 'a company quarter that the user did not limit to particular questions or topics',
                     'full company note', 'is')
    assert instructs(CONVENTION, 'always "At the cutoff price and evidence, is this stock worth investing in?"',
                     'research question', 'full company note', 'is')
    assert instructs(CONVENTION, 'the closing price used and its date, taking the last completed close '
                     'on or before the cutoff', 'state')


def test_agent_worded_question():
    # Guards against: the free-form question returning to full company notes, or
    # the table being forced on industry notes and limited requests.
    assert conclusion_form()[0] == '> [!summary] <the main question, with the closing price and its date>'
    assert instructs(CONVENTION, 'its research question and a one-sentence answer in the box, then a short judgment '
                     'for each horizon or market question', 'industry note', 'puts')


def test_three_horizons():
    text = CONVENTION.read_text()
    for row in ('| Short term, 0–3 months | Are near-term events and price behaviour favourable for buying now? |',
                "| Medium term, 3–12 months | Can the next year's earnings support the current price? |",
                '| Long term, 1–5 years | Do competitiveness and long-term value justify the current price? |'):
        assert row in text


def test_user_named_periods():
    assert instructs(CONVENTION, 'counted from the cutoff, or for the periods the user names instead',
                     'answer', 'separately', 'each horizon')
    # Guards against: a question about one period getting a limited note, or dropping the other saved rows.
    assert instructs(CONVENTION, 'a full company note with one row per period it names',
                     'asks the main question', 'in any wording', 'for any period', 'is a full request')
    assert instructs(CONVENTION, 'keep every row and add any period it lacks', 'already holds a full judgment')
    # Guards against: one table mixing conclusions made at two prices.
    assert instructs(CONVENTION, 'judge every row again at the new price', 'full request moves the cutoff later')


def test_gap_still_concludes():
    # Guards against: a missing detail leaving finished research without an answer,
    # "conditional" hiding a non-answer, or a guess passing for a fact.
    for meaning in ('**Worth it**: the evidence supports buying at the stated price',
                    '**Conditional**: the evidence supports buying only once a named, observable condition is met',
                    '**Not worth it**: the evidence does not support buying at the stated price'):
        assert instructs(CONVENTION, meaning)
    assert instructs(CONVENTION, 'exactly one, with high, medium or low confidence, the main reason and what would '
                     'change it', 'give each horizon')
    assert instructs(CONVENTION, 'an in-between confidence such as 中低 to one of the three', 'reduce')
    assert instructs(CONVENTION, 'the condition in the same cell', 'always write')
    assert instructs(CONVENTION, 'a conclusion even when evidence is missing', 'give every horizon')
    assert instructs(CONVENTION, 'is only an open item', 'small detail')
    assert instructs(CONVENTION, 'the assumption and range used, set low confidence for each horizon that depends '
                     'on it, and say what changes if the assumption is wrong', 'material unknown', 'state')
    assert instructs(CONVENTION, "another source or the researcher's own forecast, labelled as such",
                     'market estimate or transcript', 'use')
    assert 'Never present an estimate as fact or invent a source value.' in ' '.join(CONVENTION.read_text().split())
    assert instructs(CONVENTION, 'that figure, comparison or section finding, never to a horizon conclusion',
                     'pending', 'unresolved', 'undetermined', 'in any framework reference', 'applies only to')
    assert instructs(CONVENTION, 'once every horizon has a conclusion and nothing else the user asked for is '
                     'unanswered; other gaps are open items', 'full company note is `complete')
    # Guards against: the shared writing rules still withholding what the convention requires.
    writing = FINANCE / 'references/report-writing.md'
    assert instructs(writing, 'If required context or analysis cannot be supported, state the missing evidence '
                     'and the finding it prevents')
    assert instructs(US / 'references/financial-analysis.md', 'the missing line or disclosure and the finding it '
                     'prevents', 'name')
    assert instructs(writing, "governs a full company note's horizon conclusions and `status`: evidence gaps lower "
                     'confidence but do not withhold a conclusion', 'research notes')
    assert instructs(writing, "except a full company note's horizon conclusions, which are still given",
                     'retain the affected scope as pending')
    assert instructs(FINANCE / 'references/report-writing-examples.md', 'with low confidence and the assumption and '
                     'range stated', 'full company note', 'still give', 'depends on adoption')


def test_no_price_withholds():
    # Guards against: an old close or the company's own announcement being declined, leaving no answer.
    assert instructs(CONVENTION, 'or the older close **When to withhold** allows', 'state the closing price used',
                     'last completed close on or before the cutoff')
    assert instructs(CONVENTION, 'When the last completed close cannot be found, use the most recent older close '
                     'that can be found, however old, state its date in the Conclusion, and set low confidence for '
                     'every horizon')
    assert instructs(CONVENTION, 'counts when its period ended by the cutoff; give the period and say that the exact '
                     'trading day is not stated', 'period-end price')
    assert instructs(CONVENTION, 'When the filed report cannot be found, figures the company itself officially '
                     'published count too if they are enough to judge earnings')
    assert instructs(CONVENTION, 'the confidence of every horizon that depends on them',
                     'say in the conclusion that they are used in its place', 'lower')
    text = ' '.join(CONVENTION.read_text().split())
    assert 'Never use a price dated after the cutoff.' in text
    assert 'Media or third-party figures alone do not count.' in text
    assert instructs(US / 'SKILL.md', 'When no filing can be found, official issuer figures still support horizon '
                     'conclusions with lower confidence')
    assert instructs(US / 'references/valuation-and-risk.md', 'If no price dated on or before the cutoff can be '
                     'found, say so')
    assert instructs(CONVENTION, 'only when no share price can be found at all, or no usable official financial '
                     'statement exists, by the cutoff', 'withhold horizon conclusions')
    assert instructs(CONVENTION, 'counts as usable', "an earlier period's statement")
    # Guards against: withholding for a price that sits in a table of a saved presentation.
    assert instructs(CONVENTION, 'every saved original and data file, including the tables inside them, as well as '
                     'the web sources', 'before withholding', 'search')
    assert instructs(CONVENTION, 'say in the summary box which is missing, and list what was searched below it',
                     'in place of the one-sentence conclusion and the table')
    assert instructs(CONVENTION, 'complete the other analyses and set `partial`', 'then')


def test_conclusion_table():
    question, summary, header, _, *rows, _ = [line for line in conclusion_form() if line]
    assert summary == '> <one-sentence conclusion>'
    assert header == '| Horizon | Conclusion | Confidence | Main reason | What would change it |'
    assert [row.split(' (to ')[0] for row in rows] == ['| Short term', '| Medium term', '| Long term']
    assert all('| <high, medium or low> |' in row for row in rows)


def test_merged_rating():
    assert instructs(CONVENTION, 'but never merge them into one buy, hold or sell rating', 'horizons may differ')


def test_section_names_horizon():
    assert instructs(CONVENTION, "which horizon's conclusion it affects and how, or that it affects none",
                     'full company note', 'each financial, operating, industry, forecast, valuation or technical '
                     'section', 'says')


def test_compared_by_horizon():
    # Guards against: a change since the last judgment going unnoticed, or a limited
    # or earlier-layout quarter in between breaking the comparison.
    assert conclusion_form()[-2:] == ['', '<for each horizon, whether the judgment changed since <YYYYQq> and why; '
                                      'or that this is the first judgment>']
    assert instructs(CONVENTION, 'for each horizon whether the judgment changed since the most recent earlier saved '
                     'quarter that holds an investment judgment, and why, naming that quarter',
                     'directly under the table', 'state')
    assert instructs(CONVENTION, 'counts as an earlier quarter; skip any quarter that holds no investment judgment, '
                     'such as one saved for a limited request', 'one saved in the earlier layout')
    assert instructs(CONVENTION, 'If the periods differ, say so')


def test_first_judgment():
    assert instructs(CONVENTION, 'If no earlier quarter holds an investment judgment, say that this is the first '
                     'judgment')
    assert instructs(CONVENTION, 'Omit the comparison when conclusions are withheld')


def test_older_judgment_as_written():
    # Guards against: old wording being forced into the three conclusions, or an earlier
    # note being rewritten to fit. test_multi_note_edit covers earlier-layout files.
    assert instructs(CONVENTION, 'a judgment in older wording as written, citations apart, instead of mapping it to '
                     'the three conclusions', 'quote')
    assert instructs(CONVENTION, 'every earlier note unedited when making this comparison', 'leave')
    # Guards against: asking about a quarter saved in an older form getting no conclusions, or
    # any other request rewriting it.
    assert instructs(CONVENTION, 'the full conclusion the same way, but only when a full request is for its quarter',
                     'any other saved note lacking a horizon table', 'gets')
    # Guards against: that new conclusion erasing the old advice, or an old three-period table
    # passing for a horizon table so the note never gets the new one.
    assert instructs(CONVENTION, "that conclusion's text unchanged below it, under a `###` heading in the Conclusion "
                     'section naming its cutoff or date', 'put it above the earlier conclusion', 'keep')
    assert instructs(CONVENTION, 'one of the three conclusions above with its confidence',
                     'lacking a horizon table', 'gives each period')
    assert instructs(CONVENTION, 'an `- Update` note', 'earlier-layout quarter', 'gets it in')


def test_limited_answer():
    # Guards against: a later full request leaving the limited answer in place or starting
    # a second note, or a limited request wiping out a full judgment.
    assert instructs(CONVENTION, 'one question, or only named topics, gets a limited company note', 'request for')
    assert instructs(CONVENTION, 'update the same note under [Saving and updating](#saving-and-updating), and replace '
                     'the limited conclusion and its statement with the full conclusion', 'later full request')
    assert instructs(CONVENTION, 'keep that judgment and its table, and update only what the answer affects',
                     'limited request', 'already holds a full judgment')
    # Guards against: a question asked today answered at an old note's price, or evidence already used cut off.
    assert instructs(CONVENTION, "the later of the limited note's `as_of` and the skill's default cutoff",
                     'unless the user gives a cutoff', 'use')
    assert instructs(CONVENTION, 'set `as_of` to it in the first save and recheck what the limited answer said',
                     'when that moves the cutoff later')
    assert instructs(CONVENTION, 'is [read-only](#reading-earlier-research): answer in the conversation and leave the '
                     'note unedited', "a user's cutoff earlier than that `as_of")
    assert instructs(CONVENTION, 'the cutoff that **Limited requests** gives', 'full request', 'limited note', 'use')


def full_when_asked(text):
    """True when a sentence affirms that asking the main question gets a full note."""
    return any(re.search(r'worth (?:investing in|buying)|main question', s, re.I)
               and re.search(r'\b(?:asks?|asking|request(?:s|ing)?)\b.*\bfull\b', s, re.I)
               and not re.search(r"\b(?:not|no|never|cannot|without)\b|n't\b", s, re.I)
               for s in re.split(r'[.!?]["”]?(?:\s|$)', ' '.join(text.split())))


def test_companyrequest_askingmainquestion_getsfullnote():
    """A request asking only whether the stock is worth investing in gets the full judgment."""
    assert full_when_asked('A request that asks the main question itself is a full request.')
    assert not full_when_asked('A request that asks the main question itself is not a full request.')
    assert full_when_asked(CONVENTION.read_text())


def test_unlabelled_partial_view():
    # Guards against: a partial answer passing for a full judgment.
    assert instructs(CONVENTION, 'states that question or those topics, answers in one sentence and says that the note '
                     'is not a full investment judgment', 'its summary box')
    assert instructs(CONVENTION, 'has no horizon table', 'its conclusion')
    assert instructs(CONVENTION, 'follows the limited-request rule there', 'limited company note')


def test_suitability_answered_separately():
    # Guards against: a personal answer changing the stock's conclusions, a guess about
    # missing details, or a personal period replacing the note's horizons.
    assert instructs(CONVENTION, 'Judge whether the stock suits the user only when the user has given all three of '
                     'holdings, investment period and risk tolerance')
    assert instructs(CONVENTION, "name what is missing and give the stock's conclusions only",
                     'asks', 'any of the three is missing')
    assert instructs(CONVENTION, "in the conversation, separately, and leave the stock's conclusions unchanged",
                     'when all three are given', 'answer')
    assert instructs(CONVENTION, "leaves the note's horizons as they are; only periods named for the research replace "
                     'them', 'investment period', 'given as a personal detail')
    # Guards against: "is it right for me?" getting a limited note when no judgment is saved.
    assert instructs(CONVENTION, "from the quarter's saved full judgment; when there is none, treat the question as "
                     'a full request', "take the stock's conclusions")


def test_suitability_saved_in_note():
    assert instructs(CONVENTION, 'Do not save those details or that answer unless the user asks')


def test_unrequested_not_partial():
    assert instructs(CONVENTION, 'leave the status unaffected', 'sections', "outside the user's request")


def test_update_settles():
    update = '`<prefix> - Update <YYYY-MM-DD>.md`'
    assert instructs(CONVENTION, update, 'earlier-layout quarter', 'add', 'one note')
    assert instructs(CONVENTION, 'settles its quarter for every check', 'once', 'marker is removed')


def test_multi_note_edit():
    assert instructs(CONVENTION, 'every old file unedited, in place and undeleted', 'leave')


def test_unclear_forecast_open():
    assert instructs(CONVENTION, 'leave that comparison open', 'name')
    assert instructs(CONVENTION, 'label it `reconstructed`', 'compare')
    # Guards against: an empty table when the previous quarter forecast nothing.
    assert instructs(CONVENTION, 'that no earlier forecast exists to compare, in place of the table, in a first '
                     'quarter or when the previous quarter has no forecast or still-open row', 'say')
    # Guards against: a missing eligible row being compared, or a later row
    # winning over one written before the actual came out.
    text = ' '.join(CONVENTION.read_text().split())
    steps = ['information cutoff precedes', 'there are none, leave the comparison open',
             'use the last one written before', 'all were written afterwards']
    positions = [text.find(step) for step in steps]
    assert -1 not in positions and positions == sorted(positions)
    assert instructs(CONVENTION, 'the last one written before', 'use')
    # Guards against: an open forecast disappearing after one quarter, or a
    # replaced one staying open forever or displacing the row to compare.
    assert instructs(CONVENTION, 'every row still open in the previous quarter', 'next quarter', 'copies')
    assert instructs(CONVENTION, 'step 3 would choose that later row', 'close', 'superseded', 'same author')


def test_numbered_citations():
    # Guards against: long links in the text, a source with two numbers, or a citation
    # Obsidian draws as a checkbox or a link.
    assert 'with a citation for each key number>' in skeleton()
    assert not re.search(r'\]\(', skeleton())
    assert instructs(CONVENTION, '[research-note-rules](research-note-rules.md)', 'follow', 'new quarter note')
    assert instructs(CONVENTION, 'one number for each source throughout the note', 'use')
    assert instructs(CONVENTION, '`[3]`, `[3, p. 7]`, `[5, 61:35]`', 'add the page', 'recording time')
    text = ' '.join(CONVENTION.read_text().split())
    assert 'Never start a list item with a citation' in text
    assert 'never put `(` directly after one' in text
    assert instructs(CONVENTION, 'its own number, even at the same URL', 'separately published document',
                     'release version', 'gets')
    assert 'Its local original is not a second source.' in text
    assert instructs(CONVENTION, 'also gets a numbered entry', 'names only as rejected or unused')


def test_source_columns_present():
    note = skeleton()
    assert ('\n1. <title> — <publisher> — <URL> — <language> — published <YYYY-MM-DD> — covers <period> — '
            'accessed <YYYY-MM-DD> — [[data/<YYYYQq>/<file, with extension>|local original]]\n') in note
    assert instructs(CONVENTION, "in its place in the note's language, such as `published unknown` (發布日期不明)",
                     'publication date is unknown', 'say so')
    assert instructs(CONVENTION, 'the set phrases for source entries and comparison results too', 'translate')
    # Guards against: a section dropped, or a cell left blank, because it has nothing to hold.
    assert instructs(CONVENTION, 'Open items and Previous quarter even when empty, and state there that nothing is '
                     'open or that no earlier quarter is saved', 'keep')
    assert instructs(CONVENTION, 'a missing one to a note in the form above', 'an update adds')
    assert instructs(CONVENTION, '`—` in the empty cells of such a row', 'put')
    for path, literal in ((CONVENTION, 'document type, version and status such as preliminary or revised in the title'),
                          (INDUSTRY, 'the release version and status such as preliminary or revised in its title'),
                          (US / 'references/earnings-call-sources.md', "in its source entry's title the issuer")):
        assert instructs(path, literal, '(?:put|puts)'), path.name
    assert '| Actual | Difference | Actual source and publication date | Result |' in note
    # Guards against: news, web pages and other companies' releases filling data/.
    assert instructs(CONVENTION, 'official documents of the company or market being studied', 'originals')
    assert instructs(CONVENTION, 'only a link with the publication date', 'news', "other companies' documents")


def test_post_cutoff_excluded():
    assert instructs(CONVENTION, 'information published after the cutoff', 'exclude')


def test_every_saved_file_limit():
    # Guards against: a 48 MB annual report, or any other oversized file, filling the vault.
    assert instructs(CONVENTION, 'originals, data files and charts alike', 'limit covers')
    assert instructs(CONVENTION, "each file's size before it goes into the vault", 'check')
    assert instructs(CONVENTION, 'only the rows the note uses', 'data would exceed the limit', 'save')


def test_exactly_5_mb_saved():
    assert instructs(CONVENTION, 'only when it is at most 5 MB (5,000,000 bytes)', 'save a file in the vault')


def test_oversized_source_row():
    # Guards against: an unsaved original being skipped, or untraceable from the note.
    assert instructs(CONVENTION, 'in the temporary folder and read it there as needed',
                     'keep', 'original over the limit')
    assert instructs(CONVENTION, 'its source entry with the official URL and publication date',
                     'one left out by the size limit', 'keep')


def test_link_without_reason():
    assert instructs(CONVENTION, '`over 5 MB, not saved` in place of the local original link', 'write')
    assert instructs(CONVENTION, 'the entry after the access date for every other source that is only linked', 'end')


def test_existing_files_kept():
    assert instructs(CONVENTION, 'already in the vault whatever its size', 'link', 'original')
    assert instructs(CONVENTION, 'never a reason to delete, move or change a file already in the vault, '
                     'larger ones included', 'the limit is')


# --- W1-01: U.S. quarterly skill

def us_quarterly_text():
    return '\n'.join(p.read_text() for p in US_QUARTERLY_FILES)


def test_us_links_convention():
    assert instructs(US / 'SKILL.md', '[research notes](../../references/research-notes.md)', 'save')


def test_us_single_note():
    # Guards against: a U.S. quarter split over several notes, written by several
    # helpers at once, skipped while unfinished, or using headings that break the
    # fixed sections.
    skill = US / 'SKILL.md'
    assert instructs(skill, '`<YYYYQq> <ticker> <company>.md` directly in the company folder', 'save', 'one note')
    assert instructs(skill, 'main conversation writes the note', 'only')
    assert instructs(skill, 'before starting the next one', 'finish', 'unfinished')
    assert instructs(US / 'references/sec-acquisition.md', '`data/<YYYYQq>/` in the company folder',
                     'copy only the cited filings', 'convention allows into')
    assert 'cycles/' not in us_quarterly_text()
    template = re.search(r'^```markdown\n(.*?)^```$', (US / 'references/synthesis.md').read_text(), re.M | re.S)[1]
    assert re.findall(r'^#+', template, re.M) == ['###', '###', '###', '####']


def test_us_shared_sources():
    # Guards against: every section repeating the company profile or its own source list.
    assert instructs(US / 'references/research-method.md', "once in the note's source list", 'list', 'each source')
    assert instructs(US / 'SKILL.md', "the note's single company profile, source list and open items", 'refer')


def test_us_storage_call():
    # Guards against: any quarterly instruction still requiring the removed storage method.
    found = re.findall(r'research_store|discover\(|publish\(|analysis_inputs|candidate_notes|'
                       r'registration|manifest identity|digest|SHA-256|version-1|'
                       r'market-claims|PyYAML|templates/', us_quarterly_text())
    assert not found


def test_us_forecast_vs_actual():
    assert instructs(US / 'references/forward-forecast.md',
                     'against the published actual', 'compare', 'prior')
    assert instructs(US / 'references/forward-forecast.md', 'including a restated one', 'choose')


def test_us_post_release_forecast():
    assert instructs(US / 'references/forward-forecast.md', 'as `reconstructed`', 'label')
    assert 'ineligible for realized' not in ' '.join(us_quarterly_text().split())


def test_us_old_format_prior():
    link = '[earlier research](../../references/research-notes.md#reading-earlier-research)'
    assert instructs(US / 'SKILL.md', link, 'read')
    assert instructs(CONVENTION, 'readable text, including dated subfolders', 'use')


def test_us_old_file_edit():
    assert instructs(US / 'SKILL.md', "the convention's `- Update` note", 'saved as several notes', 'add')


SEC_GUIDE = US / 'references/sec-acquisition.md'


def test_declined_uses_issuer_site():
    # Guards against: a run stopping, or improvising a route, when the user gives no contact.
    skill = US / 'SKILL.md'
    assert instructs(skill, 'once per request, for every quarter and company in it, and continue without '
                     'waiting for the answer', 'ask the user')
    assert instructs(skill, "and other documents from the company's official investor site",
                     'take filings', 'results releases')
    assert instructs(SEC_GUIDE, '[SEC contact](../SKILL.md#sec-contact) rule', 'quarterly research',
                     'declines or leaves the request unanswered', 'follow')


def test_sec_requested_anyway():
    skill = US / 'SKILL.md'
    assert instructs(skill, 'Do not open or request any SEC site, sec.gov pages included, even where the search '
                     'scope or the earnings-call guide names EDGAR', 'user declines', 'leaves the request unanswered',
                     'or asks to leave sec out', 'error leaves the contact unusable')
    assert instructs(skill, 'an industry study started from this company quarter', 'this rule also covers')
    assert instructs(skill, 'Do not run the acquisition script or any other tool against SEC, '
                     'and do not invent a contact')
    assert instructs(SEC_GUIDE, "on the issuer's site, or on the SEC filing page only when the SEC contact "
                     'rule allows using SEC', 'read 8-k exhibits')


def test_note_names_gaps():
    assert instructs(US / 'SKILL.md', 'that SEC was not used because no contact was given, and exactly which data '
                     'is missing as a result', 'list under open items')
    assert instructs(US / 'SKILL.md', 'give that reason instead', 'user asked to leave sec out',
                     'or an error left the contact unusable')


def test_silent_gap():
    # Guards against: the exemption reaching gaps nobody declined, or data found elsewhere.
    skill = US / 'SKILL.md'
    assert instructs(skill, 'a gap row for data only SEC has is acceptable without consulting SEC',
                     'when the user declined or asked to leave sec out')
    assert instructs(skill, 'that the item still waits for the contact', 'unanswered or the error remains', 'say')


def test_contact_still_acquires():
    assert instructs(US / 'SKILL.md', 'acquire missing SEC evidence as above, unless the user asks to leave SEC out',
                     'when a contact is saved or the user gives one')
    assert instructs(US / 'SKILL.md', '[sec-acquisition.md](references/sec-acquisition.md)',
                     'required sec evidence is missing', 'follow')


def test_fallback_replaces_acquisition():
    # Guards against: opening SEC pages, or using the investor site, before the contact check.
    assert instructs(US / 'SKILL.md', 'before opening any SEC site', 'run acquisition')


# --- Company skills leave horizon conclusions to the shared rule

TW = FINANCE / 'skills/tw-equity-research'
RULE = 'references/research-notes.md#company-investment-judgment)'
JUDGMENT_FILES = [US / 'SKILL.md', US / 'README.md', *(US / 'references' / f'{name}.md' for name in (
    'synthesis', 'research-method', 'valuation-and-risk', 'forward-forecast', 'industry-and-competition',
    'technical-analysis')),
    TW / 'SKILL.md', *(TW / 'references' / f'{name}.md' for name in (
        'synthesis', 'analysis-framework', 'valuation-and-risk-template'))]


def withholding(text):
    """Sentences that hold back a conclusion because evidence is missing, not one figure or finding."""
    allowed = (r'(?:figure|comparison) or finding pending|unresolved drivers|reused and left pending'
               r'|withholds these conclusions and stays partial if no share price')
    english = [s for s in re.split(r'[.!?](?:\s|$)', re.sub(allowed, '', ' '.join(text.split())))
               if re.search(r'\b(?:conclusions?|judgments?|decisions?|recommendations?|ratings?|questions?|outlook|analysis'
                            r'|affected ones)\b', s, re.I)
               and re.search(r'\b(?:pending|undetermined|defer(?:red)?|unresolved|insufficient|waits for'
                             r'|withh[oe]ld(?:s|ing)?|(?:do|does|must) not (?:give|state|draw))\b', s, re.I)]
    chinese = [s for s in re.split(r'[。；\n]', re.sub(r'(?:數字或發現|的數字或發現明確列為)待補', '', text))
               if re.search(r'結論|判斷|立場|合理定價', s) and re.search(r'待補(?!證據|分析)|待定|暫緩|無法判定|不足以形成|不下結論', s)]
    return english + chinese


def test_skills_gap_still_concludes():
    # Guards against: a company skill stopping at a gap the shared rule tells it to bridge.
    skill, method = US / 'SKILL.md', US / 'references/research-method.md'
    synthesis, valuation = US / 'references/synthesis.md', US / 'references/valuation-and-risk.md'
    forecast = US / 'references/forward-forecast.md'
    assert instructs(skill, f'as the [company investment judgment](../../{RULE} requires',
                     'horizon conclusion', 'is still given')
    assert instructs(skill, "by the convention's [note form](../../references/research-notes.md#note-form)",
                     'set `status')
    assert instructs(synthesis, f'the conclusion given under the [company investment judgment](../../../{RULE}',
                     'for each horizon', 'explain')
    assert instructs(synthesis, 'label the price or return direction as an assumption with its range',
                     'only the operating direction')
    assert instructs(synthesis, 'still give the horizon conclusion', 'price target lacks a defensible basis', 'omit')
    assert instructs(method, f'follow the [company investment judgment](../../../{RULE}', 'horizon conclusions')
    assert instructs(valuation, 'give one from stated assumptions, labelled as such, and name the missing input',
                     'too little to support a range')
    assert instructs(forecast, 'state the assumption and range used in its place, label the result as an assumption '
                     'and name the gap', 'horizon conclusion depends on a missing input')
    for path in (valuation, forecast):
        assert 'Never present an assumed range as fact or invent a source value.' in ' '.join(path.read_text().split())
    assert instructs(US / 'README.md', 'lowers that confidence', 'missing data')
    assert instructs(US / 'references/industry-and-competition.md',
                     'comparison or finding pending when comparability or corroboration is insufficient', 'leave')

    skill, synthesis = (TW / 'SKILL.md').read_text(), (TW / 'references/synthesis.md').read_text()
    assert affirms(skill, '仍要給出', ('各期間的結論', f'依[公司投資判斷](../../{RULE}'))
    assert affirms(skill, '的假設與區間，並標示為推估', ('缺少依據時寫明',))
    assert affirms(skill, '列入未完成事項', ('未通過門檻的項目',))
    assert affirms(skill, '[筆記格式](../../references/research-notes.md#note-form)設定', ('`status` 依',))
    assert affirms(synthesis, f'依[公司投資判斷](../../../{RULE}給出每個期間的結論', ('證據有缺口時仍',))
    assert affirms(synthesis, '每個期間的結論及信心', ('寫出',))
    assert affirms(skill, '降低該結論的信心', ('影響某個期間的結論時',))
    assert affirms(synthesis, '標明假設並降低信心', ('依賴尚未驗證的估值時',))
    assert '先前各季都沒有投資判斷時，寫明這是首次建立判斷。' in synthesis
    assert affirms((TW / 'references/analysis-framework.md').read_text().replace('；', '。'),
                   f'依[公司投資判斷](../../../{RULE}給出', ('各期間的結論仍',))
    template = (TW / 'references/valuation-and-risk-template.md').read_text()
    assert affirms(template, '的假設與區間，並標示為推估', ('獨立參照缺失時，寫明合理定價',))
    assert '推估不寫成事實，也不捏造來源數字。' in template


def test_skills_defer_decision():
    assert withholding('Leave the affected question pending.') and withholding('必要結論缺乏證據時，明確列為待補。')
    assert withholding('If evidence is missing, withhold the conclusion.') and withholding('資料不足時不下結論。')
    assert withholding('Do not give a long-term conclusion without demand data.')
    assert not withholding('Leave the affected figure pending. The conclusion is still given.')
    assert {str(p): found for p in JUDGMENT_FILES if (found := withholding(p.read_text()))} == {}
    # Guards against: a second definition of horizons or a rating beside the shared conclusions,
    # and the Taiwan data gate deciding `complete` again.
    synthesis = (US / 'references/synthesis.md').read_text()
    assert not re.search(r'12–60|\| Investment recommendation|hold rating', synthesis)
    assert '`complete`' not in (TW / 'SKILL.md').read_text()


def test_full_request_updates_limited_quarter():
    # Guards against: skipping saved quarters also skipping one that only answered a limited request.
    assert instructs(US / 'SKILL.md', f'update that note as the rule for [limited requests](../../{RULE} says '
                     'instead of skipping it', 'when a full request names a quarter saved only as a limited note or '
                     'one lacking a horizon table')
    assert affirms((TW / 'SKILL.md').read_text(), f'依[有限要求的規則](../../{RULE}更新該筆記',
                   ('完整研究要求的季度只存有回答部分問題或缺少各期間結論表的筆記',))


# --- W1-03: industry skill

INDUSTRY = FINANCE / 'skills/industry-research/SKILL.md'


def test_industry_company_sections():
    # Guards against: company observations or the recap going to separate notes, or
    # found companies being looked up in a note new company quarters do not have.
    assert instructs(INDUSTRY, "company's section under `Companies`", 'researched', 'summarize', 'link')
    assert instructs(INDUSTRY, "same quarter's note", 'recap', 'updating')
    assert instructs(INDUSTRY, '`Industry and competition` section', 'include', 'companies named')


def test_company_question_before_marker_removed():
    # Guards against: a run stopped before the question passing for "none selected",
    # or company studies starting while the industry quarter is still unfinished.
    assert instructs(INDUSTRY, '`company question` in its `Update in progress` marker', 'creating', 'list')
    assert instructs(INDUSTRY, 'propose in-industry companies', 'once every section', 'conclusion included', 'saved')
    assert instructs(INDUSTRY, 'then take `company question` out of the marker', 'record the answer')
    assert instructs(INDUSTRY, 'after the marker is removed', 'start', 'company studies', 'only')
    assert instructs(INDUSTRY, 'still lists `company question`', 'ask', 'when')
    assert instructs(INDUSTRY, 'before starting or continuing company studies', 'holds the marker', 'finish it')


# --- One citation form in all three quarterly skills

QUARTERLY_FILES = [*US_QUARTERLY_FILES, TW / 'SKILL.md', *sorted((TW / 'references').glob('*.md')), INDUSTRY,
                   FINANCE / 'references/report-writing.md', FINANCE / 'references/search-scope.md']


def test_skills_cite_by_number():
    # Guards against: a skill still asking for links in the text beside the shared numbered form.
    old = re.compile(r'sources? links?|sources table|Sources rows?|link all operands|來源連結|附連結|附原始來源|附可回查來源', re.I)
    assert {p.name: found for p in QUARTERLY_FILES if (found := old.findall(' '.join(p.read_text().split())))} == {}
    assert instructs(US / 'references/research-method.md', 'claim that could change the conclusion', 'cite', 'each')
    assert instructs(INDUSTRY, 'every source it rests on', 'cite', 'each material claim')
    assert affirms((TW / 'SKILL.md').read_text(), '`[3, 第 7 頁]`', ('標註資料來源的編號',))
    assert affirms((TW / 'references/analysis-framework.md').read_text(), '來源編號', ('重要主張標註',))


def test_prose_follows_sentence_rules():
    assert instructs(CONVENTION, '[sentence-clarity](sentence-clarity.md)', 'follow', 'paragraphs')
    # Guards against: a price, threshold or assumption the reader cannot trace, and a check that never runs.
    assert instructs(CONVENTION, 'the reason for choosing it and its calculation', 'where the text first derives a '
                     'condition price, threshold or key assumption', 'each end of a range', 'give')
    assert instructs(CONVENTION, 'how the two fit together', 'one price serves two purposes', 'explain')
    # Guards against: the writer judging its own prose, or a reason made up to satisfy the reader.
    text = ' '.join(CONVENTION.read_text().split())
    assert instructs(CONVENTION, 'required for every new or updated note', 'this step')
    assert ("before removing the marker or closing an update that has none, start one fresh subagent with the host's "
            'agent tool, without asking the user.' in text)
    assert instructs(CONVENTION, 'the changed passages once with the same list', 'the same subagent, or a fresh one', 'check')
    assert instructs(US / 'SKILL.md', 'a fresh subagent for the required [reader check]', 'start')
    assert affirms((TW / 'SKILL.md').read_text(), '全新的 subagent 執行必做的[讀者檢查]', ('啟動',))
    assert instructs(CONVENTION, "from evidence already in the note's sources", 'fix every place')
    assert instructs(CONVENTION, 'an assumption, why this value was chosen and what another value would change', 'say')
    assert 'Never invent a reason.' in text
    # Guards against: a fix rewriting what the user or an earlier judgment said, or an update
    # turning into a rewrite of the whole note.
    limits = text.split('within these limits:')[1]
    for kept in ('text the user wrote or edited', 'a quotation', 'an earlier conclusion or forecast row the note keeps',
                 'the metric, basis or period of a carried forecast row', 'the search record of a gap'):
        assert kept in limits.split('Never change or delete ')[1].split('.')[0], kept
    assert instructs(CONVENTION, 'a needed explanation beside it', 'put')
    assert instructs(CONVENTION, 'the names of the changed sections', 'for an update', 'give')
    assert instructs(CONVENTION, 'only on places in the changed passages and what they affect', 'act')
    assert instructs(CONVENTION, 'and published by the cutoff', 'fix every place')
    # Guards against: a skipped check the user never hears about.
    assert re.search(r'When the host has no agent tool, or its rules bar starting an agent the user did not request, '
                     r'work through the same list yourself', text)
    assert re.search(r'in the reply and in any method section that no second reader checked the text', text)
    assert '「你可以使用 subagent」' in text
    assert '「你可以使用 subagent」' in (FINANCE / 'README.md').read_text()
    assert 'Do not skip a step of the reasoning' in (FINANCE / 'references/sentence-clarity.md').read_text()


def test_quarterly_links_stay_in_plugin():
    # Guards against: a finance-only install missing a rule its quarter notes need.
    for path in [*QUARTERLY_FILES, CONVENTION]:
        text = re.sub(r'^````?.*?^````?$', '', path.read_text(), flags=re.M | re.S)
        for target in re.findall(r'\]\((?!https?:|#)([^)#\s]+)', text):
            linked = (path.parent / target).resolve()
            assert linked.is_file() and FINANCE in linked.parents, (path.name, target)


def test_source_numbers_kept_on_update():
    # Guards against: an update renumbering sources, or dropping one and shifting the rest.
    assert instructs(CONVENTION, 'every existing source number, and number new sources after the highest number in '
                     'the text or the source list', 'keep')
    assert instructs(CONVENTION, 'the entry of a source no longer cited, marked `no longer cited`', 'keep')
    # Guards against: an interrupted save giving one number to two sources.
    assert instructs(CONVENTION, "a source's entry before any text that cites it", 'save')
    assert instructs(CONVENTION, 'the entry of any cited number that lacks one', 'updating or resuming', 'first restore')
    assert instructs(CONVENTION, "the claim's source again instead of guessing", 'is unclear', 'find')
    # Guards against: a copied row or quotation keeping the numbers of the note it came from.
    assert instructs(CONVENTION, "each number or source link with this note's own citation and add its source entry",
                     'carried or quoted from another note', 'forecast rows and older judgments included', 'replace')
    assert instructs(CONVENTION, 'its metric, basis and period as written, citations apart',
                     'copying a prior forecast row', 'leave')


def test_earlier_form_kept():
    # Guards against: an older note converted or left with two citation styles, or its
    # sources ignored by the next quarter.
    assert instructs(CONVENTION, 'with source links in its text instead of numbers is in the **earlier form**, '
                     'whatever other sections it has', 'a saved note that cites')
    assert instructs(CONVENTION, 'has no citations yet and no Contents section', 'so is one that')
    assert instructs(CONVENTION, 'that form in every update, new passages and the remaining sections of an unfinished '
                     'note included', 'keep')
    assert instructs(CONVENTION, 'source link in the text wherever this page or a skill asks for a citation', 'use')
    assert instructs(CONVENTION, 'a row to its Sources table', 'ask for a source entry', 'add')
    assert ('Add no summary box, contents or method section to it, and leave any the user added.'
            in ' '.join(CONVENTION.read_text().split()))
    assert instructs(CONVENTION, 'source links and Sources table of a note in the earlier form as well as numbered '
                     'sources', 'read')


# --- W2-01: the replaced saving method is gone

REPO = FINANCE.parent
REMOVED_MODULES = ('research_store', 'market_research', 'research_markdown', 'industry_notes',
                   'industry_update', 'work_assessment', 'assess_work', 'market_evidence')


def test_storage_scripts_absent():
    # Guards against: the replaced saving code or its note templates shipping again.
    assert not [name for name in REMOVED_MODULES if list(FINANCE.rglob(f'{name}.py'))]
    assert not list((US / 'templates').glob('*'))


def test_shipped_storage_reference():
    # Guards against: a shipped file still requiring or advertising the replaced saving method.
    removed = re.compile('|'.join(REMOVED_MODULES) + r'|finance_schema|finance_role|version-1|'
                         r'industry-research-data|candidate_notes|protected checkpoint|'
                         r'managed (?:equities|research|Obsidian) folder|[(/]templates/')
    shipped = [p for plugin in (FINANCE, REPO / 'obsidian') for p in plugin.rglob('*')
               if p.is_file() and not {'tests', '__pycache__', '.pytest_cache'} & set(p.relative_to(plugin).parts)]
    found = {(p.relative_to(REPO).as_posix(), term)
             for p in [*shipped, REPO / 'README.md', REPO / '.claude-plugin/marketplace.json']
             for term in removed.findall(' '.join(p.read_text(errors='ignore').split()))}
    # Reading old notes needs their marker; nothing else may mention it.
    assert found == {('obsidian-finance/references/research-notes.md', 'finance_schema')}


def test_report_writing_checks_version_timing_filing_items_and_forecast_table():
    # Guards against: repeating the observed multi-company research errors —
    # conflating event vs publication/version dates or quote vs earnings-release
    # dates, omitting high-frequency primary-filing disclosures, and dropping
    # the 7-column Forecast table format required by research-notes.md.
    report = FINANCE / 'references/report-writing.md'
    text = ' '.join(report.read_text().split())
    assert 'event date' in text.lower() and 'publication' in text.lower()
    assert 'quote date' in text.lower() and 'earnings-release date' in text.lower()
    assert 'customer concentration' in text.lower() and 'without summing' in text.lower()
    assert 'inventory provisions' in text.lower()
    assert 'purchase' in text.lower() and 'cancellable' in text.lower()
    assert 'company-defined' in text.lower() and 'simplified' in text.lower()
    assert '7-column table' in text.lower()
    assert 'research-notes.md' in text


def test_research_notes_flexible_staging_without_mandatory_per_section_save():
    # Guards against: REQ-12 regression where saving rules still mandate a
    # separate write per section instead of flexible staging.
    text = ' '.join(CONVENTION.read_text().split())
    assert 'Save each section before starting the next' not in text
    assert 'optional, not mandatory' in text
    # Guards against: a skill's order of work restating the retired rule beside the shared one.
    assert instructs(US / 'SKILL.md', 'in stages or as a whole once ready', 'save')
    assert instructs(INDUSTRY, 'in stages or as a whole once ready', 'save')
    assert affirms((TW / 'SKILL.md').read_text(), '或全部備妥後一次寫入', ('分階段存進筆記',))
    per_section = re.compile(r'own write|before starting the next, and repeat|save each section|write one section'
                             r'|才開始下一節|每一節各自', re.I)
    for skill in (US, TW, INDUSTRY.parent):
        assert not per_section.findall(' '.join((skill / 'SKILL.md').read_text().split())), skill.name


def test_us_guidance_covers_insider_filings():
    # Guards against: each run improvising how Form 4 is fetched or which period it covers,
    # and a note passing a partly read period off as complete.
    skill = US / 'SKILL.md'
    guide = ' '.join(SEC_GUIDE.read_text().split())
    assert "/scripts/insider.py' --ticker" in guide.replace(' \\', '')
    assert all(f'`{option}`' in guide for option in ('--ticker', '--from', '--as-of', '--output-dir'))
    assert 'Never open or download Form 4 documents by hand' in guide
    assert instructs(skill, '[insider command](references/sec-acquisition.md#insider-filings)', 'run')
    assert instructs(skill, "the previous saved quarter's exact cutoff time", 'start at')
    assert instructs(skill, 'the earliest such date', 'filings unread', 'start at')
    assert instructs(skill, 'the first day of its fiscal quarter', 'states', 'coverage', 'start at')
    # Guards against: a start at or after the cutoff, which the command refuses.
    assert instructs(skill, 'the first day of the researched fiscal quarter', 'lacks an earlier saved quarter',
                     "falls on or after this note's cutoff", 'start at')
    assert instructs(skill, 'the period covered', 'state in the note')
    assert instructs(skill, 'every filing left unread, with its date and reason', 'state in the note')
    assert instructs(skill, 'only when the status is `empty`', 'none was found')

