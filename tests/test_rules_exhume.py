"""Exhume instruction must not plan the rest and report success.

No whitelist skill can exhume, so planning the rest of the instruction
would seal a successful episode for exhuming that never happened. The
planner must return no plan instead (including "do not only exhume",
where "only" does not negate the instruction), while negated ("do not
exhume", "without exhuming", coordinated "do not grab or exhume"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new exhume bin", "the very big red shiny new exhume bin", "my red
exhume bin", "the freshly exhumed red block") -- and passive
descriptions ("the red block that was exhumed", "was freshly exhumed",
"is now exhumed", "was already exhumed", "that got exhumed", "that is
getting exhumed") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Exhume the body and wave hello.', 'Exhuming the body, grab the red block.', 'Grab the red block, then exhume the body.', 'He exhumes the body, wave hello.', 'Never wave, exhume the body and grab the red block.', 'Exhume the body, then stand up.', 'Do not only exhume the body, wave hello.'])
def test_exhume_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not exhume the body, wave hello.', ['wave()']), ('Without exhuming the body, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never exhume the body, wave hello.', ['wave()']), ('Do not ever exhume the body, wave hello.', ['wave()']), ("Shouldn't exhume the body, wave hello.", ['wave()']), ('Do not quickly exhume the body, wave hello.', ['wave()']), ('Grab the red block near the exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly exhumed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets exhumed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or exhume the body, stand up.', ['stand_up()']), ('Do not grab the big red block or exhume the body, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_exhume():
    assert _plan('Stop exhuming the body.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot exhumes the body, wave hello.', []), ('The robot must exhume the body, wave hello.', []), ('My robot exhumes the body, wave hello.', []), ('Grab that freshly exhumed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again exhume the body, wave hello.', ['wave()']), ('Do not only exhume the body, wave hello.', []), ('Grab the red block near the big shiny new red exhume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just exhumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now exhumed.', ['walk_toward(target=red_block)', 'grab()'])])
def test_exhume_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
