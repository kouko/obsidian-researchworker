"""Insider filings through the insider.py entry point with an injected transport."""
# concern: a filing lost or misreported without notice, or the saved SEC contact reaching an output

from http.client import IncompleteRead
import json
from pathlib import Path
import sys
from urllib.error import HTTPError

import pytest

SCRIPTS = Path(__file__).parents[1] / 'skills/us-equity-research/scripts'
sys.path.insert(0, str(SCRIPTS))
import insider
import sec_contact

CONTACT = {'name': 'Fictional Operator', 'email': 'nobody@example.invalid'}
REGISTRY = 'https://www.sec.gov/files/company_tickers.json'
SUBMISSIONS = 'https://data.sec.gov/submissions/'
ARCHIVES = 'https://www.sec.gov/Archives/edgar/data/320193/'
OFFICER = ('Doe Jane', '<isDirector>0</isDirector><isOfficer>1</isOfficer><officerTitle>CFO</officerTitle>')


def accession(number):
    return f'0000320193-25-{number:06d}'


def listed(number, filed='2025-08-05', accepted='2025-08-05T20:30:00.000Z', form='4', document=None):
    return dict(accessionNumber=accession(number), filingDate=filed, acceptanceDateTime=accepted,
                form=form, primaryDocument=document or f'xslF345X05/doc{number}.xml')


def columns(rows):
    return {key: [row[key] for row in rows] for key in listed(1)}


def row(code='S', direction='D', shares='<value>100</value>', price='<value>12.50</value>',
        ownership='<directOrIndirectOwnership><value>D</value></directOrIndirectOwnership>',
        tag='nonDerivativeTransaction', after='<value>900</value>'):
    activity = '' if tag.endswith('Holding') else (
        '<transactionDate><value>2025-08-01</value></transactionDate>'
        f'<transactionCoding><transactionFormType>4</transactionFormType>'
        f'<transactionCode>{code}</transactionCode></transactionCoding>'
        f'<transactionAmounts><transactionShares>{shares}</transactionShares>'
        f'<transactionPricePerShare>{price}</transactionPricePerShare>'
        f'<transactionAcquiredDisposedCode><value>{direction}</value></transactionAcquiredDisposedCode>'
        '</transactionAmounts>')
    return (f'<{tag}><securityTitle><value>Common Stock</value></securityTitle>{activity}'
            f'<postTransactionAmounts><sharesOwnedFollowingTransaction>{after}'
            '</sharesOwnedFollowingTransaction></postTransactionAmounts>'
            f'<ownershipNature>{ownership}</ownershipNature></{tag}>')


def form(rows='', derivative='', owners=(OFFICER,), kind='4', issuer='0000320193', extra=''):
    people = ''.join(
        f'<reportingOwner><reportingOwnerId><rptOwnerName>{name}</rptOwnerName></reportingOwnerId>'
        f'<reportingOwnerRelationship>{role}</reportingOwnerRelationship></reportingOwner>'
        for name, role in owners)
    return ('<?xml version="1.0"?><ownershipDocument>'
            f'<documentType>{kind}</documentType><issuer><issuerCik>{issuer}</issuerCik></issuer>{people}'
            f'<nonDerivativeTable>{rows}</nonDerivativeTable>'
            f'<derivativeTable>{derivative}</derivativeTable>{extra}</ownershipDocument>')


@pytest.fixture
def execute(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setattr('time.sleep', lambda seconds: None)
    sec_contact.save(CONTACT)

    def run(rows, documents, start='2025-07-28', cutoff='2025-10-31', pages=(), responses=None):
        answers = {
            REGISTRY: {'0': {'ticker': 'AAPL', 'cik_str': 320193, 'title': 'Apple Inc.'}},
            SUBMISSIONS + 'CIK0000320193.json': {'cik': '0000320193', 'tickers': ['AAPL'],
                'filings': {'recent': columns(rows), 'files': list(pages)}},
            **{f'{ARCHIVES}{accession(n).replace("-", "")}/doc{n}.xml': body
               for n, body in documents.items()},
            **(responses or {})}
        calls = []

        def fetch(url, headers):
            assert headers['User-Agent'] == 'Fictional Operator nobody@example.invalid'
            calls.append(url)
            answer = answers[url]
            if isinstance(answer, Exception):
                raise answer
            if isinstance(answer, bytes):
                return answer
            return (answer if isinstance(answer, str) else json.dumps(answer)).encode()

        summary = insider.run(['--ticker', 'AAPL', '--from', start, '--as-of', cutoff,
                               '--output-dir', str(tmp_path / 'out')], fetch)
        captured = capsys.readouterr()
        path = Path(summary['run_path']) if summary['run_path'] else None
        shown = json.dumps(summary, ensure_ascii=False) + captured.out + captured.err
        for file in path.rglob('*') if path else ():
            shown += file.read_text() if file.is_file() else ''
        assert not [value for value in CONTACT.values() if value in shown]
        result = json.loads(Path(summary['insider_filings']).read_text()) if summary.get('insider_filings') else None
        return summary, result, calls, captured.err
    return run


def test_reads_every_filing_in_range_with_form_details(execute):
    through_trust = ('<directOrIndirectOwnership><value>I</value></directOrIndirectOwnership>'
                     '<natureOfOwnership><value>By Trust</value></natureOfOwnership>')
    documents = {
        1: form(row('S') + row('P', 'A') + row('F') + row('M', 'A', ownership=through_trust)
                + row('G', price='<value>0</value>') + row('W', price='')
                + row('A', 'A', price='<footnoteId id="F1"/>'),
                row('M', tag='derivativeTransaction') + row(tag='derivativeHolding'),
                owners=(OFFICER, ('Doe Trust', '<isTenPercentOwner>true</isTenPercentOwner>'
                                  '<isOther>1</isOther><otherText>Trustee</otherText>')),
                extra='<aff10b5One>1</aff10b5One><footnotes><footnote id="F1">Granted for\n service</footnote></footnotes>'),
        2: form(row(tag='nonDerivativeHolding')),
        3: form(row(), kind='4/A', extra='<dateOfOriginalSubmission>2025-06-02</dateOfOriginalSubmission>'),
        4: form(row(), issuer='0000999999'),
        5: form(row()),
    }
    pages = [
        {'name': 'CIK0000320193-submissions-001.json', 'filingFrom': '2025-01-01', 'filingTo': '2025-07-28'},
        {'name': 'CIK0000320193-submissions-002.json', 'filingFrom': '2020-01-01', 'filingTo': '2025-07-27'}]
    archive = columns([listed(5, '2025-07-28', '2025-07-28T20:00:00.000Z'), listed(1),
                       listed(6, '2025-07-27', '2025-07-27T20:00:00.000Z')])
    summary, result, calls, progress = execute(
        [listed(9, '2025-11-01', '2025-11-01T20:00:00.000Z'), listed(8, form='10-Q'),
         listed(3, '2025-10-31', '2025-11-01T01:00:00.000Z', form='4/A'), listed(4), listed(2), listed(1)],
        documents, pages=pages, responses={SUBMISSIONS + 'CIK0000320193-submissions-001.json': archive})

    assert (summary['status'], summary['exit_code'], summary['unread']) == ('complete', 0, [])
    assert summary['counts'] == {'read': 4, 'without_transactions': 1, 'amendments': 1,
                                 'other_issuer': 1, 'unread': 0}
    assert len(calls) == 8 and 'companyfacts' not in ''.join(calls)
    assert 'read so far: 4' in progress
    filings = {item['accession']: item for item in result['filings']}
    assert list(filings) == [accession(n) for n in (5, 1, 2, 3)]

    first = filings[accession(1)]
    assert (first['filing_date'], first['accepted_at']) == ('2025-08-05', '2025-08-05T20:30:00.000Z')
    assert first['plan_10b5_1'] is True and filings[accession(2)]['plan_10b5_1'] is None
    assert first['owners'] == [
        {'name': 'Doe Jane', 'roles': ['officer'], 'officer_title': 'CFO', 'other_text': None},
        {'name': 'Doe Trust', 'roles': ['ten_percent_owner', 'other'], 'officer_title': None, 'other_text': 'Trustee'}]
    trades = first['transactions']
    assert [(t['code'], t['kind'], t['group']) for t in trades] == [
        ('S', 'sale', 'open_market_or_private'), ('P', 'purchase', 'open_market_or_private'),
        ('F', 'tax_withholding', 'other_change'), ('M', 'option_exercise', 'other_change'),
        ('G', 'gift', 'other_change'), ('W', 'other', 'other_change'), ('A', 'grant', 'other_change')]
    assert trades[0] == {
        'security': 'Common Stock', 'date': '2025-08-01', 'code': 'S', 'kind': 'sale',
        'group': 'open_market_or_private', 'direction': 'disposed', 'shares': '100', 'total_value': None,
        'price': '12.50', 'ownership': 'direct', 'ownership_through': None,
        'shares_owned_after': '900', 'value_owned_after': None, 'footnotes': []}
    assert (trades[3]['ownership'], trades[3]['ownership_through'], trades[3]['direction']) == (
        'indirect', 'By Trust', 'acquired')
    assert [t['price'] for t in trades[4:]] == ['0', 'not stated', 'not stated']
    assert trades[6]['footnotes'] == [
        {'id': 'F1', 'field': 'transactionPricePerShare', 'text': 'Granted for service'}]
    assert [t['code'] for t in first['derivative_transactions']] == ['M']
    assert len(first['derivative_holdings']) == 1

    holdings_only = filings[accession(2)]
    assert holdings_only['transactions'] == [] and holdings_only['holdings'][0]['shares_owned_after'] == '900'
    amendment = filings[accession(3)]
    assert (amendment['amendment'], amendment['original_submission'], amendment['original_in_period']) == (
        True, '2025-06-02', False)
    assert (Path(summary['run_path']) / first['raw_path']).read_text() == documents[1]


def _http(status):
    return HTTPError('https://example.invalid', status, CONTACT['email'], {}, None)


@pytest.mark.parametrize('listing,body,code', [
    ({}, _http(404), 'HTTP_ERROR'),
    ({}, IncompleteRead(b''), 'SOURCE_UNAVAILABLE'),
    ({}, form(row()).replace('Common Stock', CONTACT['name']), 'CONTACT_REFLECTED'),
    # The contact reaches the output once the parser drops a comment and joins the lines.
    ({}, form(row()).replace('Common Stock', CONTACT['name'].replace(' ', '<!-- x -->\n ')), 'CONTACT_REFLECTED'),
    ({}, form(row()).replace('Common Stock</value>', 'Fictional</value><b>Operator</b>'), 'CONTACT_REFLECTED'),
    ({}, form(row(), extra='<remarks>nobody@<!-- x -->example.invalid</remarks>'), 'CONTACT_REFLECTED'),
    # The SEC list says 4 while the form itself says it is an amendment.
    ({}, form(row(), kind='4/A'), 'UNEXPECTED_STRUCTURE'),
    ({}, '<!DOCTYPE ownershipDocument [<!ENTITY a "b">]>' + form(row()).partition('?>')[2], 'UNSAFE_XML'),
    ({}, '<html/>', 'UNEXPECTED_STRUCTURE'),
    ({}, '<ownershipDocument>', 'INVALID_XML'),
    ({}, form(row(price='<value>about 5</value>')), 'UNEXPECTED_STRUCTURE'),
    ({}, form(row(price='<value>1<b/>2</value>')), 'UNEXPECTED_STRUCTURE'),
    ({}, form(row(price='<amount>5</amount>')), 'UNEXPECTED_STRUCTURE'),
    ({}, form(row(), extra='<footnotes><footnote id="F1">a</footnote><footnote id="F1">b</footnote></footnotes>'),
     'UNEXPECTED_STRUCTURE'),
    ({}, form(row(tag='nonDerivativeTrade')), 'UNEXPECTED_STRUCTURE'),
    ({}, form(extra=row()), 'UNEXPECTED_STRUCTURE'),
    ({}, form(row(direction='')), 'UNEXPECTED_STRUCTURE'),
    ({}, form(row(), owners=()), 'UNEXPECTED_STRUCTURE'),
    ({'document': '../../other/doc1.xml'}, None, 'UNSAFE_DOCUMENT_NAME'),
    ({'document': 'form4.txt'}, None, 'NO_XML_DOCUMENT'),
    ({'filed': 'unknown'}, None, 'FILING_DATE_UNUSABLE'),
    ({'form': None}, None, 'INVALID_LISTING'),
])
def test_unread_filings_listed_without_contact(execute, listing, body, code):
    summary, result, calls, _ = execute([listed(1, **listing), listed(2)], {1: body, 2: form(row())})
    assert (summary['status'], summary['exit_code']) == ('partial', 2)
    assert [(item['accession'], item['code']) for item in summary['unread']] == [(accession(1), code)]
    assert summary['unread'][0]['reason'] and result['unread'] == summary['unread']
    assert [item['accession'] for item in result['filings']] == [accession(2)]
    if body is None:
        assert len(calls) == 3


@pytest.mark.parametrize('case,status,exit_code', [
    ('no filing', 'empty', 3), ('other issuer only', 'empty', 3), ('archive fails', 'partial', 2),
    ('all unread', 'partial', 2), ('contradictory pages', 'partial', 2), ('archive lacks its rows', 'partial', 2),
    ('archive is one row short', 'partial', 2), ('archive nested too deep', 'partial', 2),
    ('recent list empty beside archive', 'partial', 2), ('recent list lacks columns', 'partial', 2),
    ('archive ends before a timed start', 'complete', 0), ('contact in company name', 'failed', 1),
    ('list fails', 'failed', 1), ('unknown ticker', 'failed', 1)])
def test_unread_filings_never_look_like_none(execute, case, status, exit_code):
    page = 'CIK0000320193-submissions-001.json'
    rows, documents, pages, responses, start = [], {}, [], {}, '2025-07-28'
    if case == 'other issuer only':
        rows, documents = [listed(1)], {1: form(row(), issuer='0000999999')}
    if case == 'archive fails':
        pages, responses = [{'name': page}], {SUBMISSIONS + page: _http(404)}
    if case == 'archive lacks its rows':
        pages, responses = [{'name': page, 'filingCount': 1}], {SUBMISSIONS + page: {}}
    if case == 'archive is one row short':
        rows, documents = [listed(1)], {1: form(row())}
        pages = [{'name': page, 'filingCount': 2}]
        responses = {SUBMISSIONS + page: columns([listed(2, '2025-07-01')])}
    if case == 'archive nested too deep':
        pages, responses = [{'name': page}], {SUBMISSIONS + page: b'[' * 200_000}
    if case == 'recent list empty beside archive':
        pages, responses = [{'name': page}], {SUBMISSIONS + page: columns([listed(2, '2025-07-01')])}
    if case == 'recent list lacks columns':
        responses = {SUBMISSIONS + 'CIK0000320193.json': {
            'cik': 320193, 'tickers': ['AAPL'], 'filings': {'recent': {}, 'files': []}}}
    if case == 'archive ends before a timed start':
        # 20:00 on August 5 in New York; the filing is dated August 4 but accepted later.
        start, rows, documents = '2025-08-06T08:00:00+08:00', [listed(2, '2025-12-01')], {1: form(row())}
        pages = [{'name': page, 'filingTo': '2025-08-04'}]
        responses = {SUBMISSIONS + page: columns([listed(1, '2025-08-04', '2025-08-06T00:00:01.000Z')])}
    if case == 'contact in company name':
        responses = {REGISTRY: {'0': {'ticker': 'AAPL', 'cik_str': 320193, 'title': 'Fictional \u00a0Operator'}}}
    if case == 'all unread':
        rows, documents = [listed(1)], {1: _http(404)}
    if case == 'contradictory pages':
        rows, pages = [listed(1)], [{'name': page}]
        responses = {SUBMISSIONS + page: columns([listed(1, '2025-08-06')])}
    if case == 'list fails':
        responses = {SUBMISSIONS + 'CIK0000320193.json': _http(404)}
    if case == 'unknown ticker':
        responses = {REGISTRY: {}}
    summary, _, calls, _ = execute(rows, documents, start, pages=pages, responses=responses)
    assert (summary['status'], summary['exit_code']) == (status, exit_code)
    if case == 'contradictory pages':
        assert summary['unread'][0]['code'] == 'CONTRADICTORY_LISTING' and len(calls) == 3


@pytest.mark.parametrize('start,cutoff,filed,accepted,expected', [
    # A Taipei morning is still the previous evening in New York.
    ('2025-08-01T08:00:00+08:00', '2025-08-06T08:00:00+08:00', '2025-08-05', '2025-08-06T00:00:00.000Z', 'read'),
    ('2025-08-01T08:00:00+08:00', '2025-08-06T08:00:00+08:00', '2025-08-05', '2025-08-06T00:00:01.000Z', 'excluded'),
    ('2025-08-06T08:00:00+08:00', '2025-09-01T08:00:00+08:00', '2025-08-05', '2025-08-06T00:00:00.000Z', 'excluded'),
    ('2025-08-06T08:00:00+08:00', '2025-09-01T08:00:00+08:00', '2025-08-05', '2025-08-06T00:00:01.000Z', 'read'),
    # Accepted before the cutoff but dated the next day: only the next period has it.
    ('2025-08-01T08:00:00+08:00', '2025-08-06T10:30:00+08:00', '2025-08-06', '2025-08-06T02:10:00.000Z', 'excluded'),
    ('2025-08-06T10:30:00+08:00', '2025-09-01T08:00:00+08:00', '2025-08-06', '2025-08-06T02:10:00.000Z', 'read'),
    # Without a usable acceptance time only the boundary's own Eastern day is unsettled.
    ('2025-08-01T08:00:00+08:00', '2025-08-06T08:00:00+08:00', '2025-08-05', '', 'unread'),
    ('2025-08-06T08:00:00+08:00', '2025-09-01T08:00:00+08:00', '2025-08-05', '2025-08-05T20:00:00', 'unread'),
    ('2025-08-01T08:00:00+08:00', '2025-08-06T08:00:00+08:00', '2025-08-04', '', 'read'),
    ('2025-08-01T08:00:00+08:00', '2025-08-06T08:00:00+08:00', '2025-08-06', '', 'excluded'),
    # Plain dates use the filing date, inclusive at both ends.
    ('2025-08-05', '2025-08-05', '2025-08-05', '2025-08-06T01:30:00.000Z', 'read'),
    ('2025-08-05', '2025-08-05', '2025-08-05', '', 'read'),
])
def test_timed_boundaries_across_timezones(execute, start, cutoff, filed, accepted, expected):
    summary, _, calls, _ = execute([listed(1, filed, accepted)], {1: form(row())}, start, cutoff)
    assert (summary['counts']['read'], summary['counts']['unread'], len(calls)) == {
        'read': (1, 0, 3), 'unread': (0, 1, 2), 'excluded': (0, 0, 2)}[expected]
    if expected == 'unread':
        assert summary['unread'][0]['code'] == 'PUBLICATION_TIME_UNUSABLE'


@pytest.mark.parametrize('start,cutoff,error', [
    ('2025-08-01T08:00:00', '2025-08-05', 'INVALID_INPUT'), ('2025-08-06', '2025-08-05', 'INVALID_INPUT'),
    ('2025-08-01', '2999-01-01', 'INVALID_INPUT'), ('2025-08-01', '2999-01-01T00:00:00Z', 'INVALID_INPUT'),
    ('2025-08-01', '2025-08-05', 'TIME_ZONE_DATA_UNAVAILABLE'), ('2025-08-01', '2025-08-05', 'SEC_CONTACT_REQUIRED'),
])
def test_input_problem_stops_before_any_request(execute, monkeypatch, tmp_path, start, cutoff, error):
    if error == 'TIME_ZONE_DATA_UNAVAILABLE':
        def missing(key):
            raise insider.ZoneInfoNotFoundError(key)
        monkeypatch.setattr(insider, 'ZoneInfo', missing)
    if error == 'SEC_CONTACT_REQUIRED':
        (tmp_path / '.config/obsidian-finance/sec-contact.json').unlink()
    summary, _, calls, _ = execute([], {}, start, cutoff)
    assert summary['exit_code'] == 64 and summary['error'].startswith(error)
    assert calls == [] and not (tmp_path / 'out').exists()
