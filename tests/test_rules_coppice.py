"""Coppice instruction must not plan the rest and report success.

No whitelist skill can coppice, so planning the rest of the instruction
would seal a successful episode for coppicing that never happened. The
planner must return no plan instead (including "do not only coppice",
where "only" does not negate the instruction), while negated ("do not
coppice", "without coppicing", coordinated "do not grab or coppice"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new coppice bin", "the very big red shiny new coppice bin", "my red
coppice bin", "the freshly coppiced red block") -- and passive
descriptions ("the red block that was coppiced", "was freshly coppiced",
"is now coppiced", "was already coppiced", "that got coppiced", "that is
getting coppiced") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Coppice the hazel and wave hello.', 'Coppicing the hazel, grab the red block.', 'Grab the red block, then coppice the hazel.', 'He coppices the hazel, wave hello.', 'Never wave, coppice the hazel and grab the red block.', 'Coppice the hazel, then stand up.', 'Do not only coppice the hazel, wave hello.'])
def test_coppice_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not coppice the hazel, wave hello.', ['wave()']), ('Without coppicing the hazel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never coppice the hazel, wave hello.', ['wave()']), ('Do not ever coppice the hazel, wave hello.', ['wave()']), ("Shouldn't coppice the hazel, wave hello.", ['wave()']), ('Do not quickly coppice the hazel, wave hello.', ['wave()']), ('Grab the red block near the coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly coppiced red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets coppiced every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or coppice the hazel, stand up.', ['stand_up()']), ('Do not grab the big red block or coppice the hazel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_coppice():
    assert _plan('Stop coppicing the hazel.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot coppices the hazel, wave hello.', []), ('The robot must coppice the hazel, wave hello.', []), ('My robot coppices the hazel, wave hello.', []), ('Grab that freshly coppiced red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again coppice the hazel, wave hello.', ['wave()']), ('Do not only coppice the hazel, wave hello.', []), ('Grab the red block near the big shiny new red coppice bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just coppiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now coppiced.', ['walk_toward(target=red_block)', 'grab()'])])
def test_coppice_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
