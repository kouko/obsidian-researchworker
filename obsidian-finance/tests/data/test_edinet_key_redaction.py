# concern: an EDINET failure is reported as a successful empty result, crashes without JSON, or is cached.
"""EDINET failures name their cause and never carry the API key.

Runs the real edinet_client.py in a subprocess, directly or through
pack_jp._run_client. `requests` and `pandas` are absent from the test Python,
so stand-ins on PYTHONPATH replace them; the `requests` one answers from
routes.json and puts the full URL, key included, in its exceptions as the real
library does.
"""
from __future__ import annotations

import csv
import io
import json
import subprocess
import sys
import zipfile
from datetime import date
from pathlib import Path
from urllib.parse import quote, quote_plus

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[2] / "skills" / "data-markets" / "scripts"

KEY = "fake+key/with=odd &chars"
KEY_FORMS = (KEY, quote(KEY, safe=""), quote_plus(KEY))

REQUESTS_STUB = '''
import json, time
from pathlib import Path
from urllib.parse import urlencode

time.sleep = lambda seconds: None
HERE = Path(__file__).parent

class RequestException(Exception): pass
class HTTPError(RequestException): pass
class ConnectionError(RequestException): pass
class ReadTimeout(RequestException): pass

class Response:
    def __init__(self, url, status, content):
        self.url, self.status_code, self.content = url, status, content
    def json(self):
        return json.loads(self.content)
    def raise_for_status(self):
        if self.status_code >= 400:
            raise HTTPError(f"{self.status_code} Error for url: {self.url}")

def get(url, params=None, **kwargs):
    routes = json.loads((HERE / "routes.json").read_text())
    name = url.rsplit("/", 1)[1]
    log = HERE / "requests.log"
    earlier = log.read_text().split() if log.exists() else []
    log.write_text("\\n".join([*earlier, name]))
    answer = routes[name]
    if isinstance(answer, list):  # one answer per call, the last one repeats
        answer = answer[min(earlier.count(name), len(answer) - 1)]
    full_url = f"{url}?{urlencode(params or {})}"
    if "raise" in answer:
        raise globals()[answer["raise"]](f"Max retries exceeded with url: {full_url}")
    if "file" in answer:
        content = (HERE / answer["file"]).read_bytes()
    else:
        content = json.dumps(answer.get("json", {})).encode()
    return Response(full_url, answer.get("status", 200), content)
'''

PANDAS_STUB = '''
import csv, io

class Frame(list):
    def iterrows(self):
        return enumerate(self)

def read_csv(f, encoding, sep=",", skiprows=0, dtype=None):
    return Frame(csv.DictReader(io.StringIO(f.read().decode(encoding)), delimiter=sep))
'''

HTTP_500 = {"status": 500}
HTTP_429 = {"status": 429}
TIMEOUT = {"raise": "ReadTimeout"}
BODY_401 = {"json": {"StatusCode": 401, "message": "Access denied"}}
BODY_500 = {"json": {"metadata": {"status": "500", "message": "Internal Server Error"}}}
DOCUMENT = {"file": "document.zip"}


def listing(*items: tuple[str, str]) -> dict:
    return {"json": {"metadata": {"status": "200"}, "results": [
        {"docID": doc_id, "docTypeCode": form, "edinetCode": "E02144",
         "submitDateTime": "2026-06-20 09:00", "csvFlag": "1"}
        for doc_id, form in items
    ]}}


class Edinet:
    def __init__(self, stubs: Path, cache: Path) -> None:
        self.stubs, self.cache = stubs, cache

    def routes(self, **answers) -> None:
        """`listings` answers successive dates; other names are document ids."""
        listings = answers.pop("listings", None)
        (self.stubs / "routes.json").write_text(
            json.dumps({**answers, "documents.json": listings}))

    def python(self, *args: str) -> subprocess.CompletedProcess:
        proc = subprocess.run([sys.executable, *args], capture_output=True,
                              text=True, cwd=SCRIPTS_DIR, timeout=30)
        self.assert_no_key(proc.stdout, proc.stderr)
        return proc

    def run(self, *args: str) -> tuple[int, dict]:
        proc = self.python("edinet_client.py", *args)
        assert proc.stdout.strip(), f"no JSON on stdout; stderr={proc.stderr}"
        return proc.returncode, json.loads(proc.stdout)

    def requested(self) -> list[str]:
        return (self.stubs / "requests.log").read_text().split()

    def assert_no_key(self, *texts: str) -> None:
        saved = [p.read_bytes() for p in self.cache.rglob("*") if p.is_file()]
        for form in KEY_FORMS:
            assert not any(form in text for text in texts), f"key leaked: {texts}"
            assert not any(form.encode() in blob for blob in saved), "key was cached"


@pytest.fixture
def edinet(tmp_path, monkeypatch) -> Edinet:
    stubs, cache = tmp_path / "stubs", tmp_path / "cache"
    stubs.mkdir()
    (stubs / "requests.py").write_text(REQUESTS_STUB)
    (stubs / "pandas.py").write_text(PANDAS_STUB)
    # `uv run` executes the EDINET client; the pack's other sources just succeed.
    (stubs / "uv").write_text(
        '#!/bin/sh\nshift\ncase "$1" in\n'
        f'*/edinet_client.py) exec "{sys.executable}" "$@" ;;\n'
        '*) echo \'{"ticker": "7203", "period": "2y", "data": [{"close": 1}]}\' ;;\nesac\n')
    (stubs / "uv").chmod(0o755)

    rows = io.StringIO()
    csv.writer(rows, delimiter="\t").writerows([
        ["要素ID", "コンテキストID", "連結・個別", "値"],
        ["jpcrp_cor:NetSalesSummaryOfBusinessResults", "CurrentYearDuration", "連結", "1234"],
    ])
    with zipfile.ZipFile(stubs / "document.zip", "w") as z:
        z.writestr("XBRL_TO_CSV/jpcrp030000.csv", rows.getvalue().encode("utf-16"))
    with zipfile.ZipFile(stubs / "no_csv.zip", "w") as z:
        z.writestr("readme.txt", "no figures")

    monkeypatch.setenv("PYTHONPATH", str(stubs))
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    monkeypatch.setenv("PATH", str(stubs), prepend=":")
    monkeypatch.setenv("INVESTING_TOOLKIT_CACHE", str(cache))
    monkeypatch.setenv("EDINET_API_KEY", KEY)
    monkeypatch.syspath_prepend(str(SCRIPTS_DIR))
    import cache_util
    cache_util.save_cache(cache_util.cache_path("edinet", "code_list"),
                          {"7203": {"edinet_code": "E02144", "name": "トヨタ自動車"}})
    return Edinet(stubs, cache)


SCAN = ("--action", "list-filings", "--ticker", "7203", "--days", "3")
SUMMARY = ("--action", "filing-summary", "--ticker", "7203", "--days", "3")
DOWNLOAD = ("--action", "fetch-statements", "--doc-id", "S1")


@pytest.mark.parametrize("answer, cause", [
    (HTTP_500, "HTTP 500"),
    (HTTP_429, "HTTP 429"),
    ({"raise": "ConnectionError"}, "ConnectionError"),
    (TIMEOUT, "ReadTimeout"),
    (BODY_401, "EDINET_API_KEY"),
    (BODY_500, "HTTP 500"),
    # A 200 body with neither a status nor a filing list, echoing the key.
    ({"json": {"message": f"Access denied for {KEY}"}}, "the response is not a"),
    ({"file": "no_csv.zip"}, "the response is not a"),
])
def test_http_error_names_status_without_key(edinet, answer, cause):
    """Both kinds of request report operation and cause, and cache nothing."""
    edinet.routes(listings=[answer], S1=answer)

    code, download = edinet.run(*DOWNLOAD)
    assert code == 1
    assert "document download" in download["error"] and "S1" in download["error"]
    assert cause in download["error"]

    code, scan = edinet.run(*SCAN)
    assert code == 1
    assert "filing list" in scan["error"] and cause in scan["error"]
    assert "filings" not in scan

    # Only the seeded code list is on disk, so a retry reaches the source.
    assert [p.name for p in edinet.cache.rglob("*") if p.is_file()] == ["code_list.json"]
    edinet.routes(listings=[listing(("S1", "120"))], S1=DOCUMENT)
    assert edinet.run(*DOWNLOAD)[0] == 0
    assert edinet.run(*SCAN)[1]["filings"][0]["doc_id"] == "S1"


def test_download_unreadablezip_reportserror(edinet):
    """A cut-off ZIP gives a JSON error and does not block a later retry."""
    archive = edinet.stubs / "document.zip"
    complete = archive.read_bytes()
    archive.write_bytes(complete[:60])
    edinet.routes(S1=DOCUMENT)
    code, result = edinet.run(*DOWNLOAD)
    assert code == 1 and "S1" in result["error"]
    archive.write_bytes(complete)
    assert edinet.run(*DOWNLOAD)[0] == 0


def test_error_raised_to_python_callers_has_no_key_in_its_context(edinet):
    edinet.routes(S1=TIMEOUT)
    proc = edinet.python("-c", (
        "import edinet_client, traceback\n"
        "try: edinet_client.fetch_statements('S1')\n"
        "except Exception as e:\n"
        "    print(traceback.format_exc(), 'chained:', e.__context__, e.__cause__)\n"
    ))
    assert "ReadTimeout" in proc.stdout
    assert "chained: None None" in proc.stdout


@pytest.mark.parametrize("answers, requests_made, failures", [
    pytest.param([HTTP_500, listing(("S1", "120")), TIMEOUT], 3,
                 {"HTTP 500": 1, "ReadTimeout": 1}, id="some-dates-fail"),
    pytest.param([listing(("S1", "120")), HTTP_429], 2,
                 {"HTTP 429": 2}, id="late-rate-limit"),
])
def test_partly_failed_scan_keeps_filings_and_counts_failed_dates(
    edinet, answers, requests_made, failures,
):
    edinet.routes(listings=answers, S1=DOCUMENT)
    code, result = edinet.run(*SCAN)

    assert code == 0
    assert [f["doc_id"] for f in result["filings"]] == ["S1"]
    assert result["scan_failures"]["failed_dates"] == 2
    causes = result["scan_failures"]["causes"]
    assert len(causes) == len(failures)
    for name, dates in failures.items():
        assert [n for cause, n in causes.items() if name in cause] == [dates]
    assert len(edinet.requested()) == requests_made


@pytest.mark.parametrize("answer", [{"status": 401}, BODY_401])
def test_rejected_key_stops_scan_even_after_a_hit(edinet, answer):
    edinet.routes(listings=[listing(("S1", "120")), answer])
    code, result = edinet.run(*SCAN)
    assert code == 1
    assert "401" in result["error"] and "EDINET_API_KEY" in result["error"]
    assert len(edinet.requested()) == 2


def test_failed_scan_error_body_rate_limit_and_download_report_cause_without_key(edinet):
    """The pack payload keeps the scan failures and each download's own error."""
    import pack_jp

    edinet.routes(listings=[listing(("S1", "120"), ("S2", "140")), HTTP_429],
                  S1=HTTP_500, S2=HTTP_429)
    summary = pack_jp._run_client("edinet_client.py", list(SUMMARY))
    edinet.assert_no_key(json.dumps(summary, ensure_ascii=False))
    assert "error" not in summary
    assert summary["scan_failures"]["failed_dates"] == 2
    for field, doc_id, cause in (("latest_annual", "S1", "HTTP 500"),
                                 ("latest_quarterly", "S2", "HTTP 429")):
        assert summary[field]["doc_id"] == doc_id
        assert cause in summary[field]["error"]
        assert "key_metrics" not in summary[field]

    for cached in edinet.cache.rglob("documents_*.json"):
        cached.unlink()
    edinet.routes(listings=[BODY_500])
    failed = pack_jp._run_client("edinet_client.py", list(SUMMARY))
    edinet.assert_no_key(json.dumps(failed, ensure_ascii=False))
    assert "filing list" in failed["error"] and "HTTP 500" in failed["error"]
    assert failed["scan_failures"]["failed_dates"] == 3


BOTH = ["fundamentals", "material_events"]


@pytest.mark.parametrize("answers, incomplete, failed, filings_found", [
    pytest.param({"listings": [listing(), HTTP_429]}, BOTH, BOTH, 0,
                 id="partial-scan-without-filings"),
    pytest.param({"listings": [listing(("S1", "120"), ("E1", "180")), HTTP_429],
                  "S1": DOCUMENT}, BOTH, BOTH, 1, id="partial-scan-with-filings"),
    pytest.param({"listings": [listing(("S1", "120")), listing()], "S1": HTTP_500},
                 ["fundamentals"], ["fundamentals"], 0, id="failed-annual-download"),
    pytest.param({"listings": [listing(("S2", "140")), listing()], "S2": HTTP_500},
                 ["fundamentals"], ["fundamentals"], 0, id="failed-quarterly-download"),
    pytest.param({"listings": [listing(("S1", "120")), listing()], "S1": DOCUMENT},
                 [], [], 0, id="complete"),
    # Every date failed: each section is an error envelope, not an incomplete one.
    pytest.param({"listings": [HTTP_429]}, [], BOTH, None, id="full-failure"),
])
def test_memo_pack_reports_incomplete_edinet_sections(
    edinet, answers, incomplete, failed, filings_found,
):
    edinet.routes(**answers)
    proc = edinet.python("pack.py", "--ticker", "7203", "--pack", "memo-fetch")
    result = json.loads(proc.stdout)

    assert result["_status"]["failed_sections"] == failed
    assert result["_status"]["status"] == ("partial" if failed else "ok")
    assert proc.returncode == (2 if failed else 0)
    assert {name: result[name]["_status"] for name in BOTH
            if "_status" in result[name]} == dict.fromkeys(incomplete, "partial")
    events = result["material_events"]
    if filings_found is None:
        assert "error" in events and "error" in result["fundamentals"]["filing_summary"]
    else:
        assert len(events["filings"]) == filings_found


def test_error_body_cached_by_an_earlier_version_is_fetched_again(edinet):
    import cache_util

    cache_util.save_cache(
        cache_util.cache_path("edinet", f"documents_{date.today().isoformat()}"),
        BODY_401["json"])
    (edinet.cache / "edinet" / "doc_S1_csv.zip").write_text(json.dumps(BODY_500["json"]))
    edinet.routes(listings=[listing(("S1", "120")), listing()], S1=DOCUMENT)

    code, result = edinet.run(*SUMMARY)
    assert code == 0
    assert result["latest_annual"]["key_metrics"]["revenue"]["value"] == "1234"


def test_success_and_empty_results_are_unchanged(edinet):
    edinet.routes(listings=[listing(("S1", "120")), listing()], S1=DOCUMENT)
    code, summary = edinet.run(*SUMMARY)
    assert code == 0
    assert set(summary) == {
        "ticker", "edinet_code", "name", "name_en", "industry", "fetched_at",
        "latest_annual", "latest_quarterly", "_provenance"}
    assert summary["latest_annual"]["key_metrics"]["revenue"]["value"] == "1234"
    assert summary["latest_quarterly"] is None

    code, empty = edinet.run(*SCAN, "--forms", "350")
    assert code == 0
    assert (empty["count"], empty["filings"]) == (0, [])
    assert set(empty) == {
        "ticker", "edinet_code", "name", "scanned_days", "forms_filter", "count",
        "filings", "fetched_at", "_provenance"}
    assert len(edinet.requested()) == 4  # the empty scan was served from cache
