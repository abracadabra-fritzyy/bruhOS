"""Moor instruction must not plan the rest and report success.

No whitelist skill can moor, so planning the rest of the instruction
would seal a successful episode for mooring that never happened. The
planner must return no plan instead, while negated ("do not moor",
"without mooring", coordinated "do not grab or moor"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
moor bin", "my red moor bin", "the freshly moored red block") --
and passive descriptions ("the red block that was moored", "was freshly
moored") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Moor the boat and wave hello.', 'Mooring the boat, grab the red block.', 'Grab the red block, then moor the boat.', 'He moors the boat, wave hello.', 'Never wave, moor the boat and grab the red block.', 'Moor the boat, then stand up.'])
def test_moor_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not moor the boat, wave hello.', ['wave()']), ('Without mooring the boat, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never moor the boat, wave hello.', ['wave()']), ('Do not ever moor the boat, wave hello.', ['wave()']), ('Cannot moor the boat, wave hello.', ['wave()']), ("Shouldn't moor the boat, wave hello.", ['wave()']), ('Do not quickly moor the boat, wave hello.', ['wave()']), ('Grab the red block near the moor bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red moor bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly moored red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new moor bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red moor bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was moored.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly moored.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or moor the boat, stand up.', ['stand_up()']), ('Do not grab the big red block or moor the boat, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_moor():
    assert _plan('Stop mooring the boat.') == ['stop()']

def test_moor_review_controls():
    assert _plan('Do not only moor the wall, wave hello.') == []
    assert _plan('Do not ever again moor the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright moor bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now moored.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just moored.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got moored.') == ['walk_toward(target=red_block)', 'grab()']
