"""Cheddar instruction must not plan the rest and report success.

No whitelist skill can cheddar, so planning the rest of the instruction
would seal a successful episode for cheddaring that never happened. The
planner must return no plan instead, while negated ("do not cheddar",
"without cheddaring", coordinated "do not grab or cheddar"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old cheddar bin", "my red cheddar bin", "the freshly cheddared red block") --
and passive descriptions ("the red block that was cheddared", "was just
cheddared", "that got cheddared", "that is getting cheddared") plan exactly as
before, and stop still wins. "Do not only cheddar ..." stays an
instruction; "do not ever again cheddar ..." does not. The noun
exemption never covers a subject verb phrase ("The robot cheddars
the curd", "The robot must cheddar the curd"), while the demonstrative form
"Grab that freshly cheddared red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Cheddar the curd and wave hello.', 'Cheddaring the curd, grab the red block.', 'Grab the red block, then cheddar the curd.', 'He cheddars the curd, wave hello.', 'Never wave, cheddar the curd and grab the red block.', 'Cheddar the curd, then stand up.'])
def test_cheddar_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not cheddar the curd, wave hello.', ['wave()']), ('Without cheddaring the curd, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never cheddar the curd, wave hello.', ['wave()']), ('Do not ever cheddar the curd, wave hello.', ['wave()']), ('Cannot cheddar the curd, wave hello.', ['wave()']), ("Shouldn't cheddar the curd, wave hello.", ['wave()']), ('Do not quickly cheddar the curd, wave hello.', ['wave()']), ('Grab the red block near the cheddar bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red cheddar bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly cheddared red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old cheddar bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red cheddar bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was cheddared.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly cheddared.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got cheddared.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets cheddared every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting cheddared.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or cheddar the curd, stand up.', ['stand_up()']), ('Do not grab the big red block or cheddar the curd, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_cheddar():
    assert _plan('Stop cheddaring the curd.') == ['stop()']


def test_cheddar_review_controls():
    assert _plan('Do not only cheddar the curd, wave hello.') == []
    assert _plan('Do not ever again cheddar the curd, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now cheddared.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just cheddared.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot cheddars the curd, wave hello.') == []
    assert _plan('The robot must cheddar the curd, wave hello.') == []
    assert _plan('Grab that freshly cheddared red block.') == ['walk_toward(target=red_block)', 'grab()']
