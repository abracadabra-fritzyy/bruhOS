"""Inlay instruction must not plan the rest and report success.

No whitelist skill can inlay, so planning the rest of the instruction
would seal a successful episode for inlaying that never happened. The
planner must return no plan instead, while negated ("do not inlay",
"without inlaying", coordinated "do not grab or inlay"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
inlay bin", "my red inlay bin", "the freshly inlaid red block") --
and passive descriptions ("the red block that was inlaid", "was freshly
inlaid") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Inlay the table and wave hello.', 'Inlaying the table, grab the red block.', 'Grab the red block, then inlay the table.', 'He inlays the table, wave hello.', 'Never wave, inlay the table and grab the red block.', 'Inlay the table, then stand up.'])
def test_inlay_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not inlay the table, wave hello.', ['wave()']), ('Without inlaying the table, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never inlay the table, wave hello.', ['wave()']), ('Do not ever inlay the table, wave hello.', ['wave()']), ('Cannot inlay the table, wave hello.', ['wave()']), ("Shouldn't inlay the table, wave hello.", ['wave()']), ('Do not quickly inlay the table, wave hello.', ['wave()']), ('Grab the red block near the inlay bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red inlay bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly inlaid red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new inlay bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red inlay bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was inlaid.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly inlaid.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or inlay the table, stand up.', ['stand_up()']), ('Do not grab the big red block or inlay the table, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_inlay():
    assert _plan('Stop inlaying the table.') == ['stop()']

def test_inlay_review_controls():
    assert _plan('Do not only inlay the wall, wave hello.') == []
    assert _plan('Do not ever again inlay the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright inlay bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now inlaid.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just inlaid.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got inlaid.') == ['walk_toward(target=red_block)', 'grab()']
