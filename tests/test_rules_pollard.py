"""Pollard instruction must not plan the rest and report success.

No whitelist skill can pollard, so planning the rest of the instruction
would seal a successful episode for pollarding that never happened. The
planner must return no plan instead (including "do not only pollard",
where "only" does not negate the instruction), while negated ("do not
pollard", "without pollarding", coordinated "do not grab or pollard"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new pollard bin", "the very big red shiny new pollard bin", "my red
pollard bin", "the freshly pollarded red block") -- and passive
descriptions ("the red block that was pollarded", "was freshly pollarded",
"is now pollarded", "was already pollarded", "that got pollarded", "that is
getting pollarded") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pollard the tree and wave hello.', 'Pollarding the tree, grab the red block.', 'Grab the red block, then pollard the tree.', 'He pollards the tree, wave hello.', 'Never wave, pollard the tree and grab the red block.', 'Pollard the tree, then stand up.', 'Do not only pollard the tree, wave hello.'])
def test_pollard_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pollard the tree, wave hello.', ['wave()']), ('Without pollarding the tree, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pollard the tree, wave hello.', ['wave()']), ('Do not ever pollard the tree, wave hello.', ['wave()']), ("Shouldn't pollard the tree, wave hello.", ['wave()']), ('Do not quickly pollard the tree, wave hello.', ['wave()']), ('Grab the red block near the pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pollarded red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pollarded every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pollard the tree, stand up.', ['stand_up()']), ('Do not grab the big red block or pollard the tree, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pollard():
    assert _plan('Stop pollarding the tree.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot pollards the tree, wave hello.', []), ('The robot must pollard the tree, wave hello.', []), ('My robot pollards the tree, wave hello.', []), ('Grab that freshly pollarded red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again pollard the tree, wave hello.', ['wave()']), ('Do not only pollard the tree, wave hello.', []), ('Grab the red block near the big shiny new red pollard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just pollarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now pollarded.', ['walk_toward(target=red_block)', 'grab()'])])
def test_pollard_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
