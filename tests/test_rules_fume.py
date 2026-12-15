"""Fume instruction must not plan the rest and report success.

No whitelist skill can fume, so planning the rest of the instruction
would seal a successful episode for fuming that never happened. The
planner must return no plan instead, while negated ("do not fume",
"without fuming", coordinated "do not grab or fume"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old fume bin", "my red fume bin", "the freshly fumed red block") --
and passive descriptions ("the red block that was fumed", "was just
fumed", "that got fumed", "that is getting fumed") plan exactly as
before, and stop still wins. "Do not only fume ..." stays an
instruction; "do not ever again fume ..." does not. The noun
exemption never covers a subject verb phrase ("The robot fumes
the oak", "The robot must fume the oak"), while the demonstrative form
"Grab that freshly fumed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Fume the oak and wave hello.', 'Fuming the oak, grab the red block.', 'Grab the red block, then fume the oak.', 'He fumes the oak, wave hello.', 'Never wave, fume the oak and grab the red block.', 'Fume the oak, then stand up.'])
def test_fume_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not fume the oak, wave hello.', ['wave()']), ('Without fuming the oak, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never fume the oak, wave hello.', ['wave()']), ('Do not ever fume the oak, wave hello.', ['wave()']), ('Cannot fume the oak, wave hello.', ['wave()']), ("Shouldn't fume the oak, wave hello.", ['wave()']), ('Do not quickly fume the oak, wave hello.', ['wave()']), ('Grab the red block near the fume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red fume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly fumed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old fume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red fume bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was fumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly fumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got fumed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets fumed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting fumed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or fume the oak, stand up.', ['stand_up()']), ('Do not grab the big red block or fume the oak, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_fume():
    assert _plan('Stop fuming the oak.') == ['stop()']


def test_fume_review_controls():
    assert _plan('Do not only fume the oak, wave hello.') == []
    assert _plan('Do not ever again fume the oak, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now fumed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just fumed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot fumes the oak, wave hello.') == []
    assert _plan('The robot must fume the oak, wave hello.') == []
    assert _plan('Grab that freshly fumed red block.') == ['walk_toward(target=red_block)', 'grab()']
