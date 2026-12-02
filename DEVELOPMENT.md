# Development

## Setup
```bash
git clone https://github.com/emkay-voice/ovos-skill-convert.git
cd ovos-skill-convert
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
```

## Running tests
```bash
pytest tests/ -v
```
`tests/test_smoke.py` covers unit-alias resolution (exact match, fuzzy
match, unknown/empty input, the deliberate Danish "mil" non-mapping).
`tests/test_conversion.py` sanity-checks the actual `pint` conversion
math independent of the skill/bus layer.

## Adding a new unit category or language

Unit aliases live in `locale/<lang>/unit_aliases.json`, NOT in
`__init__.py` - see the module docstring there. This means a new
*language* can be added by translating an existing `unit_aliases.json`
without touching any Python: copy `locale/en-us/unit_aliases.json` to
`locale/<new-lang>/unit_aliases.json`, translate the alias **keys**
only (never the pint unit **values** - those are always in pint's own
vocabulary), and validate the same way other locale content in this
project is validated:
```bash
python -m ovos_localize.cli validate locale/<new-lang>
```

As of `0.0.5`, 19 of the 21 original categories are done (see README
"Status"), across 8 languages (en-us, da-dk native-speaker level; de-de,
es-es, fr-fr, it-it, nl-nl, pt-pt as a first machine-translated pass,
not yet native-speaker verified). What's left is Custom (doesn't map
onto a voice interface, likely permanently skipped).

The process below is how the existing categories were built, and
applies to any future one (a new Light approach, a category split more
finely, a new language, etc):

1. Pick the category and list the units you want spoken support for.
2. **Verify every candidate pint unit string actually resolves**,
   before writing a single alias - don't trust memory or docs. This
   caught several real mistakes while building the current categories
   (`cfm` silently parsing as centi-fermi; `us_ton`/`us_gallon` not
   existing under those exact names; `foot_candle` not existing at
   all in this pint version):
   ```python
   import pint
   u = pint.UnitRegistry()
   for candidate in ["kg", "lb", "metric_ton", "..."]:
       try:
           print("OK", candidate, u(candidate).units)
       except Exception as e:
           print("FAIL", candidate, e)
   ```
3. Add the `"<category>": {...}` block to
   `locale/en-us/unit_aliases.json` first - spoken forms
   (singular/plural/symbol) mapped to the verified pint string.
4. Add the Danish equivalent to `locale/da-dk/unit_aliases.json` **as a
   structural translation, not a literal one** - actively look for
   false-friend traps like the ones in the README's table and in that
   file's own `"_notes"` key (Danish "ton"/"pund"/"hk" all needed
   different handling than a literal translation would give). A good
   check: does this Danish word's real-world value actually equal the
   English unit it superficially resembles? If unsure, omit it rather
   than guess - an omitted unit just doesn't work yet; a wrongly
   mapped one gives a confidently wrong answer.
5. Check for **cross-category collisions** in the same language -
   `_load_unit_aliases_from_disk()` will raise at import time if two
   categories in the same file claim the same alias with different
   meanings, but it's worth deliberately checking short/symbol-like
   aliases (single letters, common abbreviations) against every other
   category in the file before adding them, not just relying on the
   exception to catch it.
6. **Check that every intentionally-omitted false-friend word actually
   stays unmapped** - don't assume "not in the alias table" is enough.
   Fuzzy matching and the raw-pint fallback in `_resolve_unit()` can
   both silently resolve a word you meant to exclude (this happened
   for real: French "livre" fuzzy-matched "litre" at exactly the 0.8
   threshold, and Dutch "pond" matched directly because `pint` itself
   defines an unrelated `pond` force unit). Check each flagged word
   like this before trusting an omission:
   ```python
   from ovos_utils.parse import match_one
   import pint
   u = pint.UnitRegistry()
   match, score = match_one("livre", list(aliases.keys()))
   print(match, score)          # is this >= 0.8?
   try:
       print(u("livre"))        # does pint itself define this?
   except Exception:
       print("pint: not defined")
   ```
   If either check comes back dangerous (or even just plausible), add
   the word to that language's `"_never_map"` list in
   `unit_aliases.json` - checked first in `_resolve_unit()`, before
   either fuzzy matching or the pint fallback get a chance to run.
   Adding words there even when nothing currently breaks is cheap
   insurance against a future `pint` version defining something new.
7. Add `test_resolve_unit_*` / `test_resolve_unit_across_categories`
   cases per language, and a `test_conversion.py` case for anything
   with a real numeric trap (offset units, two similarly-named but
   different-valued units). Add a
   `test_flagged_false_friend_words_stay_unmapped`-style case (see
   `tests/test_i18n.py`) for anything added to `_never_map`. Confirm
   `pytest tests/ -v` still passes.

## Live bus testing

Same discipline as the rest of the OVOS projects here:
- One utterance per script run.
- `time.sleep(6-10)` after sending, to give the skill time to respond
  and be captured.
- `time.sleep(30-60)` between separate test runs, to avoid queue
  contamination on the live device.
- Test device: `ovos@192.168.65.43` (systemd/venv install).

## Versioning and releasing

The version is `version` in `pyproject.toml` (PEP 440: `0.1.0a1`, `0.1.0`).
Pushing a tag `vX.Y.Z` that matches it runs the tests, builds the wheel,
publishes it to PyPI (trusted publishing) and makes a GitHub release with the
commits since the previous tag - see `.github/workflows/publish.yml`.

```bash
git commit -am "0.1.0a2"
git tag v0.1.0a2
git push && git push --tags
```

## Style / conventions

- License: Apache-2.0 (matches the other `andlo` skill repos).
- `locale/<lang-code>/` layout, not the old `dialog/vocab/<lang-code>/`
  layout.
- `skill.json` lives inside each `locale/<lang>/` folder, one per
  language.
- Present vocab/alias/intent changes for review before committing -
  same as translation work elsewhere in this project.
