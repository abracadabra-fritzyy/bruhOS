"""Burnish instruction must not plan the rest and report success.

No whitelist skill can burnish, so planning the rest of the instruction
would seal a successful episode for burnishing that never happened. The
planner must return no plan instead (including "do not only burnish",
where "only" does not negate the instruction), while negated ("do not
burnish", "without burnishing", coordinated "do not grab or burnish"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new burnish bin", "the very big red shiny new burnish bin", "my red
burnish bin", "the freshly burnished red block") -- and passive
descriptions ("the red block that was burnished", "was freshly burnished",
"is now burnished", "was already burnished", "that got burnished", "that is
getting burnished") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Burnish the brass and wave hello.', 'Burnishing the brass, grab the red block.', 'Grab the red block, then burnish the brass.', 'He burnishes the brass, wave hello.', 'Never wave, burnish the brass and grab the red block.', 'Burnish the brass, then stand up.', 'Do not only burnish the brass, wave hello.'])
def test_burnish_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not burnish the brass, wave hello.', ['wave()']), ('Without burnishing the brass, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never burnish the brass, wave hello.', ['wave()']), ('Do not ever burnish the brass, wave hello.', ['wave()']), ("Shouldn't burnish the brass, wave hello.", ['wave()']), ('Do not quickly burnish the brass, wave hello.', ['wave()']), ('Grab the red block near the burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly burnished red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets burnished every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or burnish the brass, stand up.', ['stand_up()']), ('Do not grab the big red block or burnish the brass, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_burnish():
    assert _plan('Stop burnishing the brass.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot burnishes the brass, wave hello.', []), ('The robot must burnish the brass, wave hello.', []), ('My robot burnishes the brass, wave hello.', []), ('Grab that freshly burnished red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again burnish the brass, wave hello.', ['wave()']), ('Do not only burnish the brass, wave hello.', []), ('Grab the red block near the big shiny new red burnish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just burnished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now burnished.', ['walk_toward(target=red_block)', 'grab()'])])
def test_burnish_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
