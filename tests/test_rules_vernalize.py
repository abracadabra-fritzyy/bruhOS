"""Vernalize instruction must not plan the rest and report success.

No whitelist skill can vernalize, so planning the rest of the instruction
would seal a successful episode for vernalizing that never happened. The
planner must return no plan instead (including "do not only vernalize",
where "only" does not negate the instruction), while negated ("do not
vernalize", "without vernalizing", coordinated "do not grab or vernalize"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new vernalize bin", "the very big red shiny new vernalize bin", "my red
vernalize bin", "the freshly vernalized red block") -- and passive
descriptions ("the red block that was vernalized", "was freshly vernalized",
"is now vernalized", "was already vernalized", "that got vernalized", "that is
getting vernalized") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Vernalize the seedlings and wave hello.', 'Vernalizing the seedlings, grab the red block.', 'Grab the red block, then vernalize the seedlings.', 'He vernalizes the seedlings, wave hello.', 'Never wave, vernalize the seedlings and grab the red block.', 'Vernalize the seedlings, then stand up.', 'Do not only vernalize the seedlings, wave hello.'])
def test_vernalize_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not vernalize the seedlings, wave hello.', ['wave()']), ('Without vernalizing the seedlings, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never vernalize the seedlings, wave hello.', ['wave()']), ('Do not ever vernalize the seedlings, wave hello.', ['wave()']), ("Shouldn't vernalize the seedlings, wave hello.", ['wave()']), ('Do not quickly vernalize the seedlings, wave hello.', ['wave()']), ('Grab the red block near the vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly vernalized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets vernalized every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or vernalize the seedlings, stand up.', ['stand_up()']), ('Do not grab the big red block or vernalize the seedlings, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_vernalize():
    assert _plan('Stop vernalizing the seedlings.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot vernalizes the seedlings, wave hello.', []), ('The robot must vernalize the seedlings, wave hello.', []), ('My robot vernalizes the seedlings, wave hello.', []), ('Grab that freshly vernalized red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again vernalize the seedlings, wave hello.', ['wave()']), ('Do not only vernalize the seedlings, wave hello.', []), ('Grab the red block near the big shiny new red vernalize bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just vernalized.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now vernalized.', ['walk_toward(target=red_block)', 'grab()'])])
def test_vernalize_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or vernalize the wall.', []), ('Do not merely vernalize the wall, wave hello.', []), ('Do not simply vernalize the wall, wave hello.', []), ('Do not grab or vernalize the wall, wave hello.', ['wave()']), ('Do not grab the big red block or vernalize the wall, wave hello.', ['wave()']), ('The robots vernalize seams, wave hello.', []), ('The big robots vernalize seams, wave hello.', []), ('The robots quickly vernalize seams, wave hello.', []), ('Do not just vernalize the seam, wave hello.', ['wave()']), ('Do not now vernalize the seam, wave hello.', ['wave()']), ('Grab the red block near the glass vernalize bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_vernalize_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
