"""Sentences that fit an open slot here but are another skill's: a word in days_until.voc says so."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1] / "locale"
LANGS = sorted(p.name for p in ROOT.iterdir() if (p / "days_until.voc").is_file())
#: the intent -> the word lists that rule it out, as its handler's voc_blacklist says
RULED_OUT = {'convert': ['days_until']}
#: what Emkay's routing test found here and shouldn't
OTHERS = {
    "convert": {
        "en-US": ['how many days are there between march 1 and june 5'],
        "da-DK": ['hvor mange dage er der mellem 1. marts og 5. juni', 'hvor mange uger er der til 4. juli', 'hvor mange dage er der til nytårsdag'],
        "nl-NL": ['hoeveel dagen is het nog tot 3 maart'],
        "de-DE": ['wie viele tage sind es noch bis zum 15. mai'],
    },
}


def lines(lang, name):
    return [x.strip() for x in (ROOT / lang / name).read_text(encoding="utf-8").splitlines() if x.strip()]


def ruled_out(lang, intent, said):
    """As Padatious reads an intent's blacklist: whole words."""
    return any(re.search(rf"\b{re.escape(w.lower())}\b", said.lower())
               for voc in RULED_OUT[intent] for w in lines(lang, voc + ".voc"))


@pytest.mark.parametrize("intent,lang,said", [(i, l, s) for i, by_lang in OTHERS.items() for l, ss in by_lang.items() for s in ss])
def test_another_skills_sentence_is_left_alone(intent, lang, said):
    assert ruled_out(lang, intent, said)


@pytest.mark.parametrize("lang", LANGS)
def test_our_own_sentences_are_not_ruled_out(lang):
    for intent in RULED_OUT:
        for line in lines(lang, intent + ".intent"):
            assert not ruled_out(lang, intent, line), line
