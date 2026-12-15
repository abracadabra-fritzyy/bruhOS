"""Degas instruction must not plan the rest and report success.

No whitelist skill can degas, so planning the rest of the instruction
would seal a successful episode for degassing that never happened. The
planner must return no plan instead, while negated ("do not degas",
"without degassing", coordinated "do not grab or degas"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old degas bin", "my red degas bin", "the freshly degassed red block") --
and passive descriptions ("the red block that was degassed", "was just
degassed", "that got degassed", "that is getting degassed") plan exactly as
before, and stop still wins. "Do not only degas ..." stays an
instruction; "do not ever again degas ..." does not. The noun
exemption never covers a subject verb phrase ("The robot degasses
the dough", "The robot must degas the dough"), while the demonstrative form
"Grab that freshly degassed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Degas the dough and wave hello.', 'Degassing the dough, grab the red block.', 'Grab the red block, then degas the dough.', 'He degasses the dough, wave hello.', 'Never wave, degas the dough and grab the red block.', 'Degas the dough, then stand up.'])
def test_degas_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not degas the dough, wave hello.', ['wave()']), ('Without degassing the dough, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never degas the dough, wave hello.', ['wave()']), ('Do not ever degas the dough, wave hello.', ['wave()']), ('Cannot degas the dough, wave hello.', ['wave()']), ("Shouldn't degas the dough, wave hello.", ['wave()']), ('Do not quickly degas the dough, wave hello.', ['wave()']), ('Grab the red block near the degas bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red degas bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly degassed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old degas bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red degas bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was degassed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly degassed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got degassed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets degassed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting degassed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or degas the dough, stand up.', ['stand_up()']), ('Do not grab the big red block or degas the dough, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_degas():
    assert _plan('Stop degassing the dough.') == ['stop()']


def test_degas_review_controls():
    assert _plan('Do not only degas the dough, wave hello.') == []
    assert _plan('Do not ever again degas the dough, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now degassed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just degassed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot degasses the dough, wave hello.') == []
    assert _plan('The robot must degas the dough, wave hello.') == []
    assert _plan('Grab that freshly degassed red block.') == ['walk_toward(target=red_block)', 'grab()']
