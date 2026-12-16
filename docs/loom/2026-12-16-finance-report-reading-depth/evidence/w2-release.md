# W2 release consistency

- Changed the finance patch release from 1.1.0 to 1.1.1 in both plugin manifests,
  package metadata and the finance marketplace entry. Current README and migration
  mentions match, including the stale root introduction. Historical Finance 1.0.0
  migration narrative and Obsidian 5.1.0 metadata remain unchanged.
- RED: an assertion that the finance package version equals 1.1.1 failed before
  editing. This is metadata verification, not a new executable behavior test.
- GREEN: JSON assertions confirmed all four finance version records at 1.1.1,
  the other plugin at 5.1.0, and the historical rename description intact.
- Copied the finance package to a fresh temporary directory and resolved all four
  skills' shared-reference paths there; all existed. This verifies package-local
  file availability, not installed-host loading or fresh-session behavior.
- `python3 -m pytest obsidian/tests/test_skill_inventory.py -q -p no:cacheprovider`:
  2 passed in 0.02s.
- `git diff --check`: passed. No new tests or changelog were added.
- Re-read changed paragraphs for dropped sentences, changed numbers/names,
  altered obligation words and broken references. Only current finance release
  numbers changed; the new README link resolves to the shared standard.
- Routine release synchronization earns no memory trailer. The exact commit
  message passed the deterministic privacy scan.
