"""Guilloche instruction must not plan the rest and report success.

No whitelist skill can guilloche, so planning the rest of the instruction
would seal a successful episode for guilloching that never happened. The
planner must return no plan instead, while negated ("do not guilloche",
"without guilloching", coordinated "do not grab or guilloche"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old guilloche bin", "my red guilloche bin", "the freshly guilloched red block") --
and passive descriptions ("the red block that was guilloched", "was just
guilloched", "that got guilloched", "that is getting guilloched") plan exactly as
before, and stop still wins. "Do not only guilloche ..." stays an
instruction; "do not ever again guilloche ..." does not. The noun
exemption never covers a subject verb phrase ("The robot guilloches
the plate", "The robot must guilloche the plate"), while the demonstrative form
"Grab that freshly guilloched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Guilloche the plate and wave hello.', 'Guilloching the plate, grab the red block.', 'Grab the red block, then guilloche the plate.', 'He guilloches the plate, wave hello.', 'Never wave, guilloche the plate and grab the red block.', 'Guilloche the plate, then stand up.'])
def test_guilloche_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not guilloche the plate, wave hello.', ['wave()']), ('Without guilloching the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never guilloche the plate, wave hello.', ['wave()']), ('Do not ever guilloche the plate, wave hello.', ['wave()']), ('Cannot guilloche the plate, wave hello.', ['wave()']), ("Shouldn't guilloche the plate, wave hello.", ['wave()']), ('Do not quickly guilloche the plate, wave hello.', ['wave()']), ('Grab the red block near the guilloche bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red guilloche bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly guilloched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old guilloche bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red guilloche bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was guilloched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly guilloched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got guilloched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets guilloched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting guilloched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or guilloche the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or guilloche the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_guilloche():
    assert _plan('Stop guilloching the plate.') == ['stop()']


def test_guilloche_review_controls():
    assert _plan('Do not only guilloche the plate, wave hello.') == []
    assert _plan('Do not ever again guilloche the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now guilloched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just guilloched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot guilloches the plate, wave hello.') == []
    assert _plan('The robot must guilloche the plate, wave hello.') == []
    assert _plan('Grab that freshly guilloched red block.') == ['walk_toward(target=red_block)', 'grab()']
