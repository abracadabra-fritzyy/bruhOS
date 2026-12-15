"""Cremate instruction must not plan the rest and report success.

No whitelist skill can cremate, so planning the rest of the instruction
would seal a successful episode for cremating that never happened. The
planner must return no plan instead (including "do not only cremate",
where "only" does not negate the instruction), while negated ("do not
cremate", "without cremating", coordinated "do not grab or cremate"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new cremate bin", "the very big red shiny new cremate bin", "my red
cremate bin", "the freshly cremated red block") -- and passive
descriptions ("the red block that was cremated", "was freshly cremated",
"is now cremated", "was already cremated", "that got cremated", "that is
getting cremated") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Cremate the body and wave hello.', 'Cremating the body, grab the red block.', 'Grab the red block, then cremate the body.', 'He cremates the body, wave hello.', 'Never wave, cremate the body and grab the red block.', 'Cremate the body, then stand up.', 'Do not only cremate the body, wave hello.'])
def test_cremate_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not cremate the body, wave hello.', ['wave()']), ('Without cremating the body, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never cremate the body, wave hello.', ['wave()']), ('Do not ever cremate the body, wave hello.', ['wave()']), ("Shouldn't cremate the body, wave hello.", ['wave()']), ('Do not quickly cremate the body, wave hello.', ['wave()']), ('Grab the red block near the cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly cremated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets cremated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or cremate the body, stand up.', ['stand_up()']), ('Do not grab the big red block or cremate the body, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_cremate():
    assert _plan('Stop cremating the body.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot cremates the body, wave hello.', []), ('The robot must cremate the body, wave hello.', []), ('My robot cremates the body, wave hello.', []), ('Grab that freshly cremated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again cremate the body, wave hello.', ['wave()']), ('Do not only cremate the body, wave hello.', []), ('Grab the red block near the big shiny new red cremate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just cremated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now cremated.', ['walk_toward(target=red_block)', 'grab()'])])
def test_cremate_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
