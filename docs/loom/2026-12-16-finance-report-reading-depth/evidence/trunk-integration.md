# Concurrent release integration

Defect class: concurrent release/version/document collisions after main advanced from 747a633 to 4127dd2 (#47). The parent searched whole contents of the union of 35 changed files and version-record surfaces; retained search: /private/tmp/finance-trunk-conflict-search.txt. Eight conflict surfaces: root marketplace, root README, migration guide, finance Claude/Codex manifests, finance package, finance README and inventory test. Every conflict was only a current-version line (root README had two).

Merged origin/main without committing. Preserved both oldest-first/default-cutoff additions and report-depth/example instructions. Resolved current release references to 1.2.1; historical evidence and migration history remain unchanged. No changelog exists or was created. The merge was not reset and no user notes were accessed.

RED: the existing inventory test expected 1.2.0 against merged 1.2.1 records: one failed, 42 deselected. Updated only its ordinary version expectation; no adversarial programs edited. Focused GREEN results follow after execution. Parent owns full suite, installed loading and independent fourth-round review. Earlier 1.1.1 native reports do not prove 1.2.1 loading or example adoption.

GREEN: `python3 -m pytest obsidian/tests/test_vault_search.py obsidian-finance/tests/test_research_markdown_templates.py obsidian-finance/tests/test_multi_quarter_order.py -q -p no:cacheprovider` returned 109 passed. The retained plan checker exited zero. No full suite was run by the implementer.
