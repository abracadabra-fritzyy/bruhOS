"""Topdress instruction must not plan the rest and report success.

No whitelist skill can topdress, so planning the rest of the instruction
would seal a successful episode for topdressing that never happened. The
planner must return no plan instead (including "do not only topdress",
where "only" does not negate the instruction), while negated ("do not
topdress", "without topdressing", coordinated "do not grab or topdress"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new topdress bin", "the very big red shiny new topdress bin", "my red
topdress bin", "the freshly topdressed red block") -- and passive
descriptions ("the red block that was topdressed", "was freshly topdressed",
"is now topdressed", "was already topdressed", "that got topdressed", "that is
getting topdressed") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Topdress the lawn and wave hello.', 'Topdressing the lawn, grab the red block.', 'Grab the red block, then topdress the lawn.', 'He topdresses the lawn, wave hello.', 'Never wave, topdress the lawn and grab the red block.', 'Topdress the lawn, then stand up.', 'Do not only topdress the lawn, wave hello.'])
def test_topdress_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not topdress the lawn, wave hello.', ['wave()']), ('Without topdressing the lawn, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never topdress the lawn, wave hello.', ['wave()']), ('Do not ever topdress the lawn, wave hello.', ['wave()']), ("Shouldn't topdress the lawn, wave hello.", ['wave()']), ('Do not quickly topdress the lawn, wave hello.', ['wave()']), ('Grab the red block near the topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly topdressed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets topdressed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or topdress the lawn, stand up.', ['stand_up()']), ('Do not grab the big red block or topdress the lawn, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_topdress():
    assert _plan('Stop topdressing the lawn.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot topdresses the lawn, wave hello.', []), ('The robot must topdress the lawn, wave hello.', []), ('My robot topdresses the lawn, wave hello.', []), ('Grab that freshly topdressed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again topdress the lawn, wave hello.', ['wave()']), ('Do not only topdress the lawn, wave hello.', []), ('Grab the red block near the big shiny new red topdress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just topdressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now topdressed.', ['walk_toward(target=red_block)', 'grab()'])])
def test_topdress_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or topdress the wall.', []), ('Do not merely topdress the wall, wave hello.', []), ('Do not simply topdress the wall, wave hello.', []), ('Do not grab or topdress the wall, wave hello.', ['wave()']), ('Do not grab the big red block or topdress the wall, wave hello.', ['wave()']), ('The robots topdress seams, wave hello.', []), ('The big robots topdress seams, wave hello.', []), ('The robots quickly topdress seams, wave hello.', []), ('Do not just topdress the seam, wave hello.', ['wave()']), ('Do not now topdress the seam, wave hello.', ['wave()']), ('Grab the red block near the glass topdress bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_topdress_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
