"""Winnow instruction must not plan the rest and report success.

No whitelist skill can winnow, so planning the rest of the instruction
would seal a successful episode for winnowing that never happened. The
planner must return no plan instead, while negated ("do not winnow",
"without winnowing", coordinated "do not grab or winnow"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
winnow bin", "my red winnow bin", "the freshly winnowed red block") --
and passive descriptions ("the red block that was winnowed", "was freshly
winnowed") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Winnow the grain and wave hello.', 'Winnowing the grain, grab the red block.', 'Grab the red block, then winnow the grain.', 'He winnows the grain, wave hello.', 'Never wave, winnow the grain and grab the red block.', 'Winnow the grain, then stand up.'])
def test_winnow_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not winnow the grain, wave hello.', ['wave()']), ('Without winnowing the grain, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never winnow the grain, wave hello.', ['wave()']), ('Do not ever winnow the grain, wave hello.', ['wave()']), ('Cannot winnow the grain, wave hello.', ['wave()']), ("Shouldn't winnow the grain, wave hello.", ['wave()']), ('Do not quickly winnow the grain, wave hello.', ['wave()']), ('Grab the red block near the winnow bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red winnow bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly winnowed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new winnow bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red winnow bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was winnowed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly winnowed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or winnow the grain, stand up.', ['stand_up()']), ('Do not grab the big red block or winnow the grain, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_winnow():
    assert _plan('Stop winnowing the grain.') == ['stop()']

def test_winnow_review_controls():
    assert _plan('Do not only winnow the wall, wave hello.') == []
    assert _plan('Do not ever again winnow the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright winnow bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now winnowed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just winnowed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got winnowed.') == ['walk_toward(target=red_block)', 'grab()']
