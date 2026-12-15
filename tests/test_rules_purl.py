"""Purl instruction must not plan the rest and report success.

No whitelist skill can purl, so planning the rest of the instruction
would seal a successful episode for purling that never happened. The
planner must return no plan instead, while negated ("do not purl",
"without purling", coordinated "do not grab or purl"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old purl bin", "my red purl bin", "the freshly purled red block") --
and passive descriptions ("the red block that was purled", "was just
purled", "that got purled", "that is getting purled") plan exactly as
before, and stop still wins. "Do not only purl ..." stays an
instruction; "do not ever again purl ..." does not. The noun
exemption never covers a subject verb phrase ("The robot purls
the yarn", "The robot must purl the yarn"), while the demonstrative form
"Grab that freshly purled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Purl the yarn and wave hello.', 'Purling the yarn, grab the red block.', 'Grab the red block, then purl the yarn.', 'He purls the yarn, wave hello.', 'Never wave, purl the yarn and grab the red block.', 'Purl the yarn, then stand up.'])
def test_purl_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not purl the yarn, wave hello.', ['wave()']), ('Without purling the yarn, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never purl the yarn, wave hello.', ['wave()']), ('Do not ever purl the yarn, wave hello.', ['wave()']), ('Cannot purl the yarn, wave hello.', ['wave()']), ("Shouldn't purl the yarn, wave hello.", ['wave()']), ('Do not quickly purl the yarn, wave hello.', ['wave()']), ('Grab the red block near the purl bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red purl bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly purled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old purl bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red purl bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was purled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly purled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got purled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets purled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting purled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or purl the yarn, stand up.', ['stand_up()']), ('Do not grab the big red block or purl the yarn, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_purl():
    assert _plan('Stop purling the yarn.') == ['stop()']


def test_purl_review_controls():
    assert _plan('Do not only purl the yarn, wave hello.') == []
    assert _plan('Do not ever again purl the yarn, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now purled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just purled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot purls the yarn, wave hello.') == []
    assert _plan('The robot must purl the yarn, wave hello.') == []
    assert _plan('Grab that freshly purled red block.') == ['walk_toward(target=red_block)', 'grab()']
