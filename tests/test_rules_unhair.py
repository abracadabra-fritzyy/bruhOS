"""Unhair instruction must not plan the rest and report success.

No whitelist skill can unhair, so planning the rest of the instruction
would seal a successful episode for unhairing that never happened. The
planner must return no plan instead, while negated ("do not unhair",
"without unhairing", coordinated "do not grab or unhair"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old unhair bin", "my red unhair bin", "the freshly unhaired red block") --
and passive descriptions ("the red block that was unhaired", "was just
unhaired", "that got unhaired", "that is getting unhaired") plan exactly as
before, and stop still wins. "Do not only unhair ..." stays an
instruction; "do not ever again unhair ..." does not. The noun
exemption never covers a subject verb phrase ("The robot unhairs
the hide", "The robot must unhair the hide"), while the demonstrative form
"Grab that freshly unhaired red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Unhair the hide and wave hello.', 'Unhairing the hide, grab the red block.', 'Grab the red block, then unhair the hide.', 'He unhairs the hide, wave hello.', 'Never wave, unhair the hide and grab the red block.', 'Unhair the hide, then stand up.'])
def test_unhair_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not unhair the hide, wave hello.', ['wave()']), ('Without unhairing the hide, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never unhair the hide, wave hello.', ['wave()']), ('Do not ever unhair the hide, wave hello.', ['wave()']), ('Cannot unhair the hide, wave hello.', ['wave()']), ("Shouldn't unhair the hide, wave hello.", ['wave()']), ('Do not quickly unhair the hide, wave hello.', ['wave()']), ('Grab the red block near the unhair bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red unhair bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly unhaired red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old unhair bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red unhair bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was unhaired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly unhaired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got unhaired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets unhaired every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting unhaired.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or unhair the hide, stand up.', ['stand_up()']), ('Do not grab the big red block or unhair the hide, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_unhair():
    assert _plan('Stop unhairing the hide.') == ['stop()']


def test_unhair_review_controls():
    assert _plan('Do not only unhair the hide, wave hello.') == []
    assert _plan('Do not ever again unhair the hide, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now unhaired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just unhaired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot unhairs the hide, wave hello.') == []
    assert _plan('The robot must unhair the hide, wave hello.') == []
    assert _plan('Grab that freshly unhaired red block.') == ['walk_toward(target=red_block)', 'grab()']
