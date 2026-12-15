"""Husk instruction must not plan the rest and report success.

No whitelist skill can husk, so planning the rest of the instruction
would seal a successful episode for husking that never happened. The
planner must return no plan instead, while negated ("do not husk",
"without husking", coordinated "do not grab or husk"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
husk bin", "my red husk bin", "the freshly husked red block") --
and passive descriptions ("the red block that was husked", "was freshly
husked") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Husk the corn and wave hello.', 'Husking the corn, grab the red block.', 'Grab the red block, then husk the corn.', 'He husks the corn, wave hello.', 'Never wave, husk the corn and grab the red block.', 'Husk the corn, then stand up.'])
def test_husk_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not husk the corn, wave hello.', ['wave()']), ('Without husking the corn, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never husk the corn, wave hello.', ['wave()']), ('Do not ever husk the corn, wave hello.', ['wave()']), ('Cannot husk the corn, wave hello.', ['wave()']), ("Shouldn't husk the corn, wave hello.", ['wave()']), ('Do not quickly husk the corn, wave hello.', ['wave()']), ('Grab the red block near the husk bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red husk bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly husked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new husk bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red husk bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was husked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly husked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or husk the corn, stand up.', ['stand_up()']), ('Do not grab the big red block or husk the corn, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_husk():
    assert _plan('Stop husking the corn.') == ['stop()']

def test_husk_review_controls():
    assert _plan('Do not only husk the wall, wave hello.') == []
    assert _plan('Do not ever again husk the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright husk bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now husked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just husked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got husked.') == ['walk_toward(target=red_block)', 'grab()']
