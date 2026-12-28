"""Read a company's SEC insider filings (Forms 4 and 4/A) for a period, using stdlib only."""

import argparse
from datetime import date, datetime, time, timezone
from http.client import HTTPException
import json
from pathlib import Path
import re
import sys
import tempfile
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import sec_client
import sec_contact
from fiscal_quarter import _date

NOT_STATED = 'not stated'
MARKET, OTHER = 'open_market_or_private', 'other_change'
KINDS = {
    'P': ('purchase', MARKET), 'S': ('sale', MARKET), 'F': ('tax_withholding', OTHER),
    'A': ('grant', OTHER), 'M': ('option_exercise', OTHER), 'G': ('gift', OTHER),
}
ROLES = {'isDirector': 'director', 'isOfficer': 'officer',
         'isTenPercentOwner': 'ten_percent_owner', 'isOther': 'other'}
TABLES = {
    'nonDerivativeTable': {'nonDerivativeTransaction': 'transactions',
                           'nonDerivativeHolding': 'holdings'},
    'derivativeTable': {'derivativeTransaction': 'derivative_transactions',
                        'derivativeHolding': 'derivative_holdings'},
}
LIMITATIONS = [
    'Purchases and sales (codes P and S) can be open-market or private transactions.',
    'No totals are given: an amendment can repeat rows of the original filing.',
    'Forms 3 and 5 are not covered.',
    'With a timed start, a filing accepted more than seven days after its filing date can be '
    'missed when it is on an older list page.',
]


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError('INVALID_INPUT: check required command arguments')


class _Unreadable(ValueError):
    """One filing cannot be used; reason never quotes source content."""

    def __init__(self, code, reason):
        super().__init__(reason)
        self.code, self.reason = code, reason


def _instant(value):
    """Return an aware datetime, or None for anything else."""
    try:
        moment = datetime.fromisoformat(value)
        return moment.astimezone(timezone.utc) if moment.tzinfo else None
    except (TypeError, ValueError, OverflowError):
        return None


class _Period:
    """Dates compare with SEC's filing date; times with the publication time."""

    def __init__(self, start, cutoff):
        try:
            self.eastern = ZoneInfo('America/New_York')
        except ZoneInfoNotFoundError:
            raise ValueError('TIME_ZONE_DATA_UNAVAILABLE: install the system time zone database '
                             'or the tzdata package') from None
        self.start, self.first_day = self._boundary(start)
        self.cutoff, self.last_day = self._boundary(cutoff)
        # A filing can be accepted days after its filing date, so a page ending just
        # before a timed start can still hold one published after it. Ceiling: a filing
        # accepted over seven days late on a skipped page is missed; raise margin to cover it.
        margin = 7 if isinstance(self.start, datetime) else 0
        self.list_from = date.fromordinal(max(1, self.first_day.toordinal() - margin))
        now = datetime.now(timezone.utc)
        timed = isinstance(self.cutoff, datetime)
        if self.cutoff > (now if timed else now.astimezone(self.eastern).date()):
            raise ValueError('INVALID_INPUT: the cutoff must not be in the future')
        if self.first_day > self.last_day or (
                timed and isinstance(self.start, datetime) and self.start >= self.cutoff):
            raise ValueError('INVALID_INPUT: the start must be before the cutoff')
        self.described = {
            'from': start, 'as_of': cutoff,
            'from_rule': self._rule(self.start, 'exclusive'),
            'as_of_rule': self._rule(self.cutoff, 'inclusive')}

    def _boundary(self, value):
        """Return the boundary and its U.S. Eastern calendar day."""
        day = _date(value)
        if day:
            return day, day
        moment = _instant(value) if re.fullmatch(
            r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(:[0-9]{2}(\.[0-9]{1,6})?)?'
            r'(Z|[+-][0-9]{2}:[0-9]{2})', value) else None
        try:
            return moment, moment.astimezone(self.eastern).date()
        except (AttributeError, OverflowError):
            raise ValueError('INVALID_INPUT: use an ISO date, or an ISO time with an offset') from None

    @staticmethod
    def _rule(boundary, ends):
        return f'publication time, {ends}' if isinstance(boundary, datetime) else 'filing date, inclusive'

    def _published_by(self, moment, filed, accepted):
        if accepted is None:
            day = moment.astimezone(self.eastern).date()
            return None if filed == day else filed < day
        return max(accepted, datetime.combine(filed, time(), self.eastern)) <= moment

    def contains(self, filed, accepted):
        """Return True, False, or None when the evidence cannot settle it."""
        before_start = (self._published_by(self.start, filed, accepted)
                        if isinstance(self.start, datetime) else filed < self.start)
        by_cutoff = (self._published_by(self.cutoff, filed, accepted)
                     if isinstance(self.cutoff, datetime) else filed <= self.cutoff)
        if before_start is True or by_cutoff is False:
            return False
        return None if None in (before_start, by_cutoff) else True


def _document_name(listed):
    if not isinstance(listed, str) or not listed.lower().endswith('.xml'):
        raise _Unreadable('NO_XML_DOCUMENT', 'SEC lists no XML document for this filing')
    match = re.fullmatch(r'(?:xsl[A-Za-z0-9]+/)?([A-Za-z0-9_][A-Za-z0-9_.-]*)', listed)
    if not match:
        raise _Unreadable('UNSAFE_DOCUMENT_NAME', 'The listed document name is not a plain XML file name')
    return match[1]


def _document_in_period(rows, period):
    """Return the document one accession's list rows name, or None outside the period."""
    placed = [(_date(row.get('filingDate')), _instant(row.get('acceptanceDateTime'))) for row in rows]
    if all(filed and period.contains(filed, accepted) is False for filed, accepted in placed):
        return None
    if any(filed is None for filed, _ in placed):
        raise _Unreadable('FILING_DATE_UNUSABLE', 'The SEC list gives no usable filing date')
    days = {filed for filed, _ in placed}
    times = {accepted for _, accepted in placed if accepted}
    if (len(days) > 1 or len(times) > 1
            or any(row.get(key) != rows[0].get(key) for row in rows for key in ('form', 'primaryDocument'))):
        raise _Unreadable('CONTRADICTORY_LISTING', 'SEC list entries for this filing contradict each other; '
                          'filing dates: ' + ', '.join(sorted(map(str, days))))
    # One entry can carry the acceptance time another entry lacks.
    inside = period.contains(days.pop(), times.pop() if times else None)
    if inside is False:
        return None
    if inside is None:
        raise _Unreadable('PUBLICATION_TIME_UNUSABLE', 'Without a usable acceptance time, '
                          'the filing could fall on either side of the period boundary')
    if not isinstance(rows[0].get('form'), str):
        raise _Unreadable('INVALID_LISTING', 'The SEC list entry has no form type')
    return _document_name(rows[0].get('primaryDocument'))


def _select(rows, cik, period):
    """Return (filings to request, unread filings) from every listed page."""
    groups = {}
    for index, row in enumerate(rows):
        accession = row.get('accessionNumber')
        valid = isinstance(accession, str) and re.fullmatch(r'[0-9]{10}-[0-9]{2}-[0-9]{6}', accession)
        groups.setdefault(accession if valid else index, []).append(row)
    selected, unread = [], []
    for accession, group in groups.items():
        # A row without a form type could be an insider filing, so it is kept.
        if not any(row.get('form') in ('4', '4/A') or not isinstance(row.get('form'), str) for row in group):
            continue
        days = {_date(row.get('filingDate')) for row in group}
        listing = dict(
            accession=None, form=next((row['form'] for row in group if row.get('form') in ('4', '4/A')), None),
            filing_date=str(days.pop()) if len(days) == 1 and None not in days else None,
            accepted_at=next((row['acceptanceDateTime'] for row in group
                              if _instant(row.get('acceptanceDateTime'))), None),
            source_url=None)
        if isinstance(accession, str):
            folder = f'https://www.sec.gov/Archives/edgar/data/{cik}/{accession.replace("-", "")}/'
            listing.update(accession=accession, source_url=f'{folder}{accession}-index.html')
        try:
            document = _document_in_period(group, period)
            if document is None:
                continue
            if listing['accession'] is None:
                raise _Unreadable('INVALID_LISTING', 'The SEC list entry has no valid accession number')
            selected.append(dict(listing, source_url=folder + document))
        except _Unreadable as exc:
            unread.append(dict(listing, code=exc.code, reason=exc.reason))
    return selected, unread


def _unexpected(what):
    return _Unreadable('UNEXPECTED_STRUCTURE', f'The form has an unexpected structure: {what}')


def _one(parent, path):
    found = parent.findall(path)
    if len(found) > 1:
        raise _unexpected(f'repeated {path}')
    return found[0] if found else None


def _text(parent, path, *, required=False):
    """Read a field stored directly or under <value>; None when it is absent or blank."""
    element = _one(parent, path)
    if element is not None:
        value = _one(element, 'value')
        # Text in or after any other child would be lost without notice.
        if (value is not None and len(value)) or any(
                child.tag not in ('value', 'footnoteId') or (child.tail or '').strip() for child in element):
            raise _unexpected(f'unknown content in {path}')
        element = element if value is None else value
    text = ' '.join((element.text or '').split()) if element is not None else ''
    if required and not text:
        raise _unexpected(f'missing {path}')
    return text or None


def _flag(parent, path):
    text = _text(parent, path)
    if text is not None and text.lower() not in ('0', '1', 'true', 'false'):
        raise _unexpected(f'invalid {path}')
    return None if text is None else text.lower() in ('1', 'true')


def _day(parent, path, *, required=False):
    text = _text(parent, path, required=required)
    if text is None:
        return None
    # XML dates may carry an offset, as in 2025-08-01-05:00.
    match = re.fullmatch(r'([0-9-]{10})(?:Z|[+-][0-9]{2}:[0-9]{2})?', text)
    if not match or _date(match[1]) is None:
        raise _unexpected(f'invalid {path}')
    return match[1]


def _number(parent, path):
    """Keep the filed decimal text, so a missing amount can never become zero."""
    text = _text(parent, path)
    if text and not re.fullmatch(r'[+-]?([0-9]+\.?[0-9]*|\.[0-9]+)', text):
        raise _unexpected(f'invalid {path}')
    return text


def _choice(parent, path, choices):
    text = _text(parent, path, required=True)
    if text not in choices:
        raise _unexpected(f'invalid {path}')
    return choices[text]


def _owner(element):
    relationship = _one(element, 'reportingOwnerRelationship')
    if relationship is None:
        raise _unexpected('missing reportingOwnerRelationship')
    return dict(name=_text(element, 'reportingOwnerId/rptOwnerName', required=True),
                roles=[role for tag, role in ROLES.items() if _flag(relationship, tag)],
                officer_title=_text(relationship, 'officerTitle'),
                other_text=_text(relationship, 'otherText'))


def _row(element, notes):
    row = dict(security=_text(element, 'securityTitle', required=True))
    if element.tag.endswith('Transaction'):
        code = _text(element, 'transactionCoding/transactionCode', required=True)
        kind, group = KINDS.get(code, ('other', OTHER))
        amounts = 'transactionAmounts/'
        row.update(
            date=_day(element, 'transactionDate', required=True), code=code, kind=kind, group=group,
            direction=_choice(element, amounts + 'transactionAcquiredDisposedCode',
                              {'A': 'acquired', 'D': 'disposed'}),
            shares=_number(element, amounts + 'transactionShares') or NOT_STATED,
            total_value=_number(element, amounts + 'transactionTotalValue'),
            price=_number(element, amounts + 'transactionPricePerShare') or NOT_STATED)
    after = 'postTransactionAmounts/'
    row.update(
        ownership=_choice(element, 'ownershipNature/directOrIndirectOwnership',
                          {'D': 'direct', 'I': 'indirect'}),
        ownership_through=_text(element, 'ownershipNature/natureOfOwnership'),
        shares_owned_after=_number(element, after + 'sharesOwnedFollowingTransaction') or NOT_STATED,
        value_owned_after=_number(element, after + 'valueOwnedFollowingTransaction'),
        footnotes=[dict(id=mark.get('id'), field=field.tag, text=notes.get(mark.get('id')))
                   for field in element.iter() for mark in field.findall('footnoteId')])
    return row


def _parse(root, cik, form, period):
    """Return the form's details, or None when it is about another issuer."""
    if root.tag != 'ownershipDocument':
        raise _unexpected('not an ownership document')
    issuer = _text(root, 'issuer/issuerCik', required=True)
    if not re.fullmatch(r'[0-9]{1,10}', issuer):
        raise _unexpected('invalid issuerCik')
    if int(issuer) != cik:
        return None
    if _text(root, 'documentType', required=True) != form:
        raise _unexpected('the form type differs from the SEC list')

    footnotes = root.findall('footnotes/footnote')
    notes = {note.get('id'): ' '.join(''.join(note.itertext()).split()) for note in footnotes}
    if len(notes) != len(footnotes):
        raise _unexpected('repeated footnote id')
    details = dict(owners=[_owner(owner) for owner in root.findall('reportingOwner')],
                   plan_10b5_1=_flag(root, 'aff10b5One'), remarks=_text(root, 'remarks'))
    if not details['owners']:
        raise _unexpected('missing reportingOwner')
    for table, kinds in TABLES.items():
        if any(child.tag not in kinds for child in root.findall(f'{table}/*')):
            raise _unexpected(f'unknown row in {table}')
        for tag, name in kinds.items():
            rows = root.findall(f'{table}/{tag}')
            if len(rows) != sum(1 for _ in root.iter(tag)):
                raise _unexpected(f'{tag} outside its table')
            details[name] = [_row(row, notes) for row in rows]

    details['amendment'] = form == '4/A'
    if details['amendment']:
        original = _day(root, 'dateOfOriginalSubmission')
        details['original_submission'] = original or NOT_STATED
        # None: no date given, or the date is the day of a timed boundary.
        details['original_in_period'] = period.contains(date.fromisoformat(original), None) if original else None
    return details


def _read(data, download, period, outcome):
    """Request each listed filing in the period and sort it into outcome."""
    cik = data['company']['cik']
    selected, unusable = _select(data['filings'], cik, period)
    outcome['unread'].extend(unusable)
    for index, listing in enumerate(selected, 1):
        source = download('form4-' + listing['accession'], listing['source_url'])
        try:
            if source['payload'] is None:
                problem = data['errors'][-1]
                raise _Unreadable(problem['code'], problem['detail'])
            details = _parse(source['payload'], cik, listing['form'], period)
            if details is None:
                outcome['other_issuer'] += 1
            else:
                outcome['filings'].append(
                    dict(listing, raw_path=f'raw/form4/{listing["accession"]}.xml', **details))
        except _Unreadable as exc:
            outcome['unread'].append(dict(listing, code=exc.code, reason=exc.reason))
        if index % 10 == 0 or index == len(selected):
            print(f'Insider filings read so far: {len(outcome["filings"])} '
                  f'({index} of {len(selected)} checked)', file=sys.stderr, flush=True)


def _write_json(path, value):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write('\n')


def _save_raw(run_path, sources):
    """Write received bytes and return the sources without their payloads."""
    (run_path / 'raw/form4').mkdir(parents=True)
    saved = []
    for source in sources:
        source = dict(source, path=None)
        raw = source.pop('raw_bytes')
        is_form = source['id'].startswith('form4-')
        # Bytes that could not be parsed cannot be fully checked for the contact.
        if source.pop('payload') is None or raw is None:
            source['sha256'] = None
        else:
            source['path'] = (f'raw/form4/{source["id"].removeprefix("form4-")}.xml' if is_form
                              else f'raw/{source["id"]}.json')
            with (run_path / source['path']).open('xb') as handle:
                handle.write(raw)
        saved.append(source)
    return saved


def _new_run(directory):
    root = Path(directory).expanduser()
    if root.is_symlink() or not root.parent.is_dir():
        raise ValueError('OUTPUT_UNAVAILABLE: choose a directory with an existing parent')
    try:
        root.mkdir(exist_ok=True)
        return Path(tempfile.mkdtemp(prefix='insider-run-', dir=root)).resolve()
    except OSError:
        raise ValueError('OUTPUT_UNAVAILABLE: choose a writable output directory') from None


def _finish(run_path, data, period, outcome):
    """Write the run's files and return the command summary."""
    def by_date(item):
        return item['filing_date'] or '', item['accepted_at'] or '', item['accession'] or ''

    filings, unread = (sorted(outcome[key], key=by_date) for key in ('filings', 'unread'))
    sources = _save_raw(run_path, data['sources'])
    # Failed filings are in the unread list; these errors concern the list itself.
    errors = [error for error in data['errors'] if not error['source'].startswith('form4-')]
    listed = any(s['id'] == 'submissions' and s['status'] == 'valid' for s in sources)
    failed = not data['company'] or not data['identity_valid'] or not listed
    status = ('failed' if failed else 'partial' if errors or unread
              else 'complete' if filings else 'empty')
    counts = dict(
        read=len(filings),
        without_transactions=sum(not (f['transactions'] or f['derivative_transactions']) for f in filings),
        amendments=sum(f['amendment'] for f in filings),
        other_issuer=outcome['other_issuer'], unread=len(unread))
    report = dict(schema_version=1, status=status, company=data['company'], period=period.described,
                  counts=counts, unread=unread, errors=errors, limitations=LIMITATIONS)
    if not failed:
        _write_json(run_path / 'insider-filings.json', dict(report, filings=filings))
    _write_json(run_path / 'manifest.json', dict(
        report, finalized=True, identity_valid=data['identity_valid'], sources=sources,
        files={} if failed else dict(insider_filings='insider-filings.json')))
    return dict(report, exit_code={'complete': 0, 'failed': 1, 'partial': 2, 'empty': 3}[status],
                run_path=str(run_path), manifest=str(run_path / 'manifest.json'),
                insider_filings=None if failed else str(run_path / 'insider-filings.json'))


def run(argv=None, fetch=None):
    """Return a JSON-ready summary, including exit_code; never log identity.

    argv is the CLI argument list. An injected fetch(url, headers) returns bytes.
    """
    parser = _Parser(description=__doc__)
    for name in ('ticker', 'from', 'as-of', 'output-dir'):
        parser.add_argument('--' + name, required=True)
    try:
        args = vars(parser.parse_args(argv))
        period = _Period(args['from'], args['as_of'])
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.-]{0,14}', args['ticker']):
            raise ValueError('INVALID_INPUT: invalid ticker')
        contact = sec_contact.load()
        run_path = _new_run(args['output_dir'])
    except ValueError as exc:
        return dict(status='failed', exit_code=64, error=str(exc), run_path=None)

    send = fetch or sec_client._fetch

    def transport(url, headers):
        try:
            return send(url, headers)
        except HTTPException:
            # A truncated response is a retryable outage of one source.
            raise ConnectionError() from None

    outcome = dict(filings=[], unread=[], other_issuer=0)
    try:
        print('Acquiring the SEC filing list', file=sys.stderr, flush=True)
        data = sec_client.acquire(
            args['ticker'], period.last_day.isoformat(), f'{contact["name"]} {contact["email"]}', transport,
            documents=(period.list_from, lambda data, download: _read(data, download, period, outcome)))
        return _finish(run_path, data, period, outcome)
    except (OSError, ValueError, TypeError):
        # Never include exception messages: they could carry source content or the contact.
        return dict(status='failed', exit_code=1, run_path=str(run_path),
                    error='OUTPUT_WRITE_FAILED: unfinished run; choose a writable new location and retry')


def main(argv=None):
    summary = run(argv)
    print(json.dumps(summary, ensure_ascii=False))
    return summary['exit_code']


if __name__ == '__main__':
    sys.exit(main())
