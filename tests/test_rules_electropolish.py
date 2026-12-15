"""Electropolish instruction must not plan the rest and report success.

No whitelist skill can electropolish, so planning the rest of the instruction
would seal a successful episode for electropolishing that never happened. The
planner must return no plan instead, while negated ("do not electropolish",
"without electropolishing", coordinated "do not grab or electropolish"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old electropolish bin", "my red electropolish bin", "the freshly electropolished red block") --
and passive descriptions ("the red block that was electropolished", "was just
electropolished", "that got electropolished", "that is getting electropolished") plan exactly as
before, and stop still wins. "Do not only electropolish ..." stays an
instruction; "do not ever again electropolish ..." does not. The noun
exemption never covers a subject verb phrase ("The robot electropolishes
the steel", "The robot must electropolish the steel"), while the demonstrative form
"Grab that freshly electropolished red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Electropolish the steel and wave hello.', 'Electropolishing the steel, grab the red block.', 'Grab the red block, then electropolish the steel.', 'He electropolishes the steel, wave hello.', 'Never wave, electropolish the steel and grab the red block.', 'Electropolish the steel, then stand up.'])
def test_electropolish_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not electropolish the steel, wave hello.', ['wave()']), ('Without electropolishing the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never electropolish the steel, wave hello.', ['wave()']), ('Do not ever electropolish the steel, wave hello.', ['wave()']), ('Cannot electropolish the steel, wave hello.', ['wave()']), ("Shouldn't electropolish the steel, wave hello.", ['wave()']), ('Do not quickly electropolish the steel, wave hello.', ['wave()']), ('Grab the red block near the electropolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red electropolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly electropolished red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old electropolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red electropolish bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was electropolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly electropolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got electropolished.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets electropolished every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting electropolished.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or electropolish the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or electropolish the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_electropolish():
    assert _plan('Stop electropolishing the steel.') == ['stop()']


def test_electropolish_review_controls():
    assert _plan('Do not only electropolish the steel, wave hello.') == []
    assert _plan('Do not ever again electropolish the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now electropolished.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just electropolished.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot electropolishes the steel, wave hello.') == []
    assert _plan('The robot must electropolish the steel, wave hello.') == []
    assert _plan('Grab that freshly electropolished red block.') == ['walk_toward(target=red_block)', 'grab()']
