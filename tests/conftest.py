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

"""Shared pytest fixtures for the unit converter skill test suite."""
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# the package is installed (pip install -e .), so it imports as it does on a device
import ovos_skill_convert as _module  # noqa: E402

UnitConverter = _module.UnitConverter
UREG = _module.UREG


@pytest.fixture
def skill(monkeypatch):
    s = UnitConverter.__new__(UnitConverter)
    s.log = MagicMock()
    s.skill_id = "ovos-skill-convert.test"
    s.status = MagicMock()
    s._bus = MagicMock()
    s._settings = {}
    monkeypatch.setattr(UnitConverter, "lang", "en-us", raising=False)
    s.res_dir = str(Path(__file__).resolve().parents[1])  # repo root, holds locale/
    s._lang_resources = {}  # OVOSSkill.resources' internal per-language cache
    s._last_quantity = None  # follow-up conversion context, see initialize()
    return s
