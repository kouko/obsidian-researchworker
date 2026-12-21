# concern: pack_cn's regime-pack output emits a credit_impulse_methodology_doc path under investing-toolkit/ that does not resolve inside obsidian-finance, so moved content still points at the source plugin layout.
"""Reference-resolution probe for the moved data-markets CN pack.

REQ-5: moved content runs without monkey-skills investing-toolkit installed,
with inter-skill reference paths resolving inside obsidian-finance.
"""

import importlib.util
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[2]
FINANCE = REPO / "obsidian-finance"
SCRIPT = FINANCE / "skills/data-markets/scripts/pack_cn.py"
EXPECTED = (
    FINANCE / "skills/analysis-macro-regime/references/"
    "credit-impulse-methodology.md"
)


def _load_pack_cn():
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("pack_cn_probe", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_pack_cn_regime_pack_methodology_path_resolves():
    """The emitted methodology path must resolve to the packaged reference
    inside obsidian-finance, not to investing-toolkit/skills/..."""
    module = _load_pack_cn()
    module._log = lambda *args, **kwargs: None
    for name in ("_nbs", "_akshare", "_fred", "_yf"):
        setattr(module, name, lambda *args, **kwargs: {})

    pack = module.pack_regime_pack()
    raw = pack["cn_specific"]["credit_impulse_methodology_doc"]

    roots = (
        FINANCE,
        FINANCE / "skills",
        REPO,
        SCRIPT.parent,
        SCRIPT.parents[1],
    )
    resolved = None
    for root in roots:
        candidate = (root / raw).resolve()
        if candidate.is_file() and candidate.is_relative_to(FINANCE.resolve()):
            resolved = candidate
            break
    assert resolved == EXPECTED.resolve(), (
        f"emitted methodology path {raw!r} does not resolve to "
        f"{EXPECTED.relative_to(REPO)} inside obsidian-finance")
