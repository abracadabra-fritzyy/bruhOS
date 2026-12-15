"""Dethatch instruction must not plan the rest and report success.

No whitelist skill can dethatch, so planning the rest of the instruction
would seal a successful episode for dethatching that never happened. The
planner must return no plan instead (including "do not only dethatch",
where "only" does not negate the instruction), while negated ("do not
dethatch", "without dethatching", coordinated "do not grab or dethatch"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new dethatch bin", "the very big red shiny new dethatch bin", "my red
dethatch bin", "the freshly dethatched red block") -- and passive
descriptions ("the red block that was dethatched", "was freshly dethatched",
"is now dethatched", "was already dethatched", "that got dethatched", "that is
getting dethatched") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Dethatch the lawn and wave hello.', 'Dethatching the lawn, grab the red block.', 'Grab the red block, then dethatch the lawn.', 'He dethatches the lawn, wave hello.', 'Never wave, dethatch the lawn and grab the red block.', 'Dethatch the lawn, then stand up.', 'Do not only dethatch the lawn, wave hello.'])
def test_dethatch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not dethatch the lawn, wave hello.', ['wave()']), ('Without dethatching the lawn, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never dethatch the lawn, wave hello.', ['wave()']), ('Do not ever dethatch the lawn, wave hello.', ['wave()']), ("Shouldn't dethatch the lawn, wave hello.", ['wave()']), ('Do not quickly dethatch the lawn, wave hello.', ['wave()']), ('Grab the red block near the dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly dethatched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets dethatched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or dethatch the lawn, stand up.', ['stand_up()']), ('Do not grab the big red block or dethatch the lawn, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_dethatch():
    assert _plan('Stop dethatching the lawn.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot dethatches the lawn, wave hello.', []), ('The robot must dethatch the lawn, wave hello.', []), ('My robot dethatches the lawn, wave hello.', []), ('Grab that freshly dethatched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again dethatch the lawn, wave hello.', ['wave()']), ('Do not only dethatch the lawn, wave hello.', []), ('Grab the red block near the big shiny new red dethatch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just dethatched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now dethatched.', ['walk_toward(target=red_block)', 'grab()'])])
def test_dethatch_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or dethatch the wall.', []), ('Do not merely dethatch the wall, wave hello.', []), ('Do not simply dethatch the wall, wave hello.', []), ('Do not grab or dethatch the wall, wave hello.', ['wave()']), ('Do not grab the big red block or dethatch the wall, wave hello.', ['wave()']), ('The robots dethatch seams, wave hello.', []), ('The big robots dethatch seams, wave hello.', []), ('The robots quickly dethatch seams, wave hello.', []), ('Do not just dethatch the seam, wave hello.', ['wave()']), ('Do not now dethatch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass dethatch bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_dethatch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
