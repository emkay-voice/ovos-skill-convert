# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The {to_unit} entity files must list exactly the unit
words in unit_aliases.json - they are generated from it by
scripts/make_unit_entities.py, and a stale copy would make Padatious
unsure about any unit added since."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
LANGS = sorted(p.name for p in LOCALE.iterdir() if (p / "unit_aliases.json").is_file())

spec = importlib.util.spec_from_file_location("make_unit_entities", ROOT / "scripts" / "make_unit_entities.py")
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)


@pytest.mark.parametrize("lang", LANGS)
@pytest.mark.parametrize("name", ["to_unit"])
def test_entity_file_matches_unit_aliases(lang, name):
    path = LOCALE / lang / f"{name}.entity"
    assert path.is_file(), f"missing {path} - run python scripts/make_unit_entities.py"
    assert path.read_text(encoding="utf-8") == gen.entity_text(LOCALE / lang), \
        f"{path} is out of date - run python scripts/make_unit_entities.py"


@pytest.mark.parametrize("lang", LANGS)
def test_never_mapped_words_are_not_entities(lang):
    import json
    data = json.loads((LOCALE / lang / "unit_aliases.json").read_text(encoding="utf-8"))
    words = set(gen.unit_words(LOCALE / lang))
    assert not words & {w.lower() for w in data.get("_never_map", [])}



@pytest.mark.parametrize("lang", LANGS)
def test_in_unit_entity_matches_unit_aliases(lang):
    path = LOCALE / lang / "in_unit.entity"
    if not gen.left_out_after_in(LOCALE / lang):
        assert not path.exists()
        return
    assert path.read_text(encoding="utf-8") == gen.in_entity_text(LOCALE / lang), \
        f"{path} is out of date - run python scripts/make_unit_entities.py"


def test_danish_today_and_this_year_are_not_conversions():
    """"hvilken dag er det i dag" and "hvad er vejret i dag" must not
    fit "{quantity} i {in_unit}": in_unit leaves out "dag" and "år"."""
    words = set((LOCALE / "da-DK" / "in_unit.entity").read_text(encoding="utf-8").split("\n")[1:])
    assert not words & {"dag", "år"}
    assert {"dage", "timer", "meter"} <= words
    for name in ("convert.intent", "convert_last.intent"):
        for line in (LOCALE / "da-DK" / name).read_text(encoding="utf-8").splitlines():
            assert " i {to_unit}" not in line, line
