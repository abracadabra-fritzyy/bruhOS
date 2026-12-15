"""Treadle instruction must not plan the rest and report success.

No whitelist skill can treadle, so planning the rest of the instruction
would seal a successful episode for treadling that never happened. The
planner must return no plan instead, while negated ("do not treadle",
"without treadling", coordinated "do not grab or treadle"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old treadle bin", "my red treadle bin", "the freshly treadled red block") --
and passive descriptions ("the red block that was treadled", "was just
treadled", "that got treadled", "that is getting treadled") plan exactly as
before, and stop still wins. "Do not only treadle ..." stays an
instruction; "do not ever again treadle ..." does not. The noun
exemption never covers a subject verb phrase ("The robot treadles
the loom", "The robot must treadle the loom"), while the demonstrative form
"Grab that freshly treadled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Treadle the loom and wave hello.', 'Treadling the loom, grab the red block.', 'Grab the red block, then treadle the loom.', 'He treadles the loom, wave hello.', 'Never wave, treadle the loom and grab the red block.', 'Treadle the loom, then stand up.'])
def test_treadle_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not treadle the loom, wave hello.', ['wave()']), ('Without treadling the loom, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never treadle the loom, wave hello.', ['wave()']), ('Do not ever treadle the loom, wave hello.', ['wave()']), ('Cannot treadle the loom, wave hello.', ['wave()']), ("Shouldn't treadle the loom, wave hello.", ['wave()']), ('Do not quickly treadle the loom, wave hello.', ['wave()']), ('Grab the red block near the treadle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red treadle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly treadled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old treadle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red treadle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was treadled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly treadled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got treadled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets treadled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting treadled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or treadle the loom, stand up.', ['stand_up()']), ('Do not grab the big red block or treadle the loom, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_treadle():
    assert _plan('Stop treadling the loom.') == ['stop()']


def test_treadle_review_controls():
    assert _plan('Do not only treadle the loom, wave hello.') == []
    assert _plan('Do not ever again treadle the loom, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now treadled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just treadled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot treadles the loom, wave hello.') == []
    assert _plan('The robot must treadle the loom, wave hello.') == []
    assert _plan('Grab that freshly treadled red block.') == ['walk_toward(target=red_block)', 'grab()']
