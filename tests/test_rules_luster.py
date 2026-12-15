"""Luster instruction must not plan the rest and report success.

No whitelist skill can luster, so planning the rest of the instruction
would seal a successful episode for lustering that never happened. The
planner must return no plan instead, while negated ("do not luster",
"without lustering", coordinated "do not grab or luster"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old luster bin", "my red luster bin", "the freshly lustered red block") --
and passive descriptions ("the red block that was lustered", "was just
lustered", "that got lustered", "that is getting lustered") plan exactly as
before, and stop still wins. "Do not only luster ..." stays an
instruction; "do not ever again luster ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lusters
the vase", "The robot must luster the vase"), while the demonstrative form
"Grab that freshly lustered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Luster the vase and wave hello.', 'Lustering the vase, grab the red block.', 'Grab the red block, then luster the vase.', 'He lusters the vase, wave hello.', 'Never wave, luster the vase and grab the red block.', 'Luster the vase, then stand up.'])
def test_luster_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not luster the vase, wave hello.', ['wave()']), ('Without lustering the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never luster the vase, wave hello.', ['wave()']), ('Do not ever luster the vase, wave hello.', ['wave()']), ('Cannot luster the vase, wave hello.', ['wave()']), ("Shouldn't luster the vase, wave hello.", ['wave()']), ('Do not quickly luster the vase, wave hello.', ['wave()']), ('Grab the red block near the luster bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red luster bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lustered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old luster bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red luster bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lustered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lustered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lustered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lustered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lustered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or luster the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or luster the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_luster():
    assert _plan('Stop lustering the vase.') == ['stop()']


def test_luster_review_controls():
    assert _plan('Do not only luster the vase, wave hello.') == []
    assert _plan('Do not ever again luster the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lustered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lustered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lusters the vase, wave hello.') == []
    assert _plan('The robot must luster the vase, wave hello.') == []
    assert _plan('Grab that freshly lustered red block.') == ['walk_toward(target=red_block)', 'grab()']
