"""Supercalender instruction must not plan the rest and report success.

No whitelist skill can supercalender, so planning the rest of the instruction
would seal a successful episode for supercalendering that never happened. The
planner must return no plan instead, while negated ("do not supercalender",
"without supercalendering", coordinated "do not grab or supercalender"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old supercalender bin", "my red supercalender bin", "the freshly supercalendered red block") --
and passive descriptions ("the red block that was supercalendered", "was just
supercalendered", "that got supercalendered", "that is getting supercalendered") plan exactly as
before, and stop still wins. "Do not only supercalender ..." stays an
instruction; "do not ever again supercalender ..." does not. The noun
exemption never covers a subject verb phrase ("The robot supercalenders
the paper", "The robot must supercalender the paper"), while the demonstrative form
"Grab that freshly supercalendered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Supercalender the paper and wave hello.', 'Supercalendering the paper, grab the red block.', 'Grab the red block, then supercalender the paper.', 'He supercalenders the paper, wave hello.', 'Never wave, supercalender the paper and grab the red block.', 'Supercalender the paper, then stand up.'])
def test_supercalender_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not supercalender the paper, wave hello.', ['wave()']), ('Without supercalendering the paper, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never supercalender the paper, wave hello.', ['wave()']), ('Do not ever supercalender the paper, wave hello.', ['wave()']), ('Cannot supercalender the paper, wave hello.', ['wave()']), ("Shouldn't supercalender the paper, wave hello.", ['wave()']), ('Do not quickly supercalender the paper, wave hello.', ['wave()']), ('Grab the red block near the supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly supercalendered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was supercalendered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly supercalendered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got supercalendered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets supercalendered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting supercalendered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or supercalender the paper, stand up.', ['stand_up()']), ('Do not grab the big red block or supercalender the paper, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_supercalender():
    assert _plan('Stop supercalendering the paper.') == ['stop()']


def test_supercalender_review_controls():
    assert _plan('Do not only supercalender the paper, wave hello.') == []
    assert _plan('Do not ever again supercalender the paper, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now supercalendered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just supercalendered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot supercalenders the paper, wave hello.') == []
    assert _plan('The robot must supercalender the paper, wave hello.') == []
    assert _plan('Grab that freshly supercalendered red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or supercalender the wall.', []), ('Do not merely supercalender the wall, wave hello.', []), ('Do not simply supercalender the wall, wave hello.', []), ('Do not solely supercalender the wall, wave hello.', []), ('Do not grab or supercalender the wall, wave hello.', ['wave()']), ('Do not grab the big red block or supercalender the wall, wave hello.', ['wave()']), ('The robots supercalender seams, wave hello.', []), ('The big robots supercalender seams, wave hello.', []), ('The robots quickly supercalender seams, wave hello.', []), ('Do not just supercalender the seam, wave hello.', ['wave()']), ('Do not now supercalender the seam, wave hello.', ['wave()']), ('Grab the red block near the glass supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children supercalender hides, wave hello.', []), ('The robots do supercalender hides, wave hello.', []), ('Do not grab the block, wave or supercalender the wall, stand up.', [])])
def test_supercalender_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or supercalender the wall.', []), ('Do not merely supercalender the wall, wave hello.', []), ('Do not simply supercalender the wall, wave hello.', []), ('Do not solely supercalender the wall, wave hello.', []), ('Do not grab or supercalender the wall, wave hello.', ['wave()']), ('Do not grab the big red block or supercalender the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor supercalender the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from supercalendering the wall, wave hello.', ['wave()']), ('Avoid supercalendering the wall, wave hello.', ['wave()']), ('Skip supercalendering the wall, wave hello.', ['wave()']), ('The robots supercalender seams, wave hello.', []), ('The big robots supercalender seams, wave hello.', []), ('The robots quickly supercalender seams, wave hello.', []), ('Do not just supercalender the seam, wave hello.', ['wave()']), ('Do not now supercalender the seam, wave hello.', ['wave()']), ('Grab the red block near the glass supercalender bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children supercalender hides, wave hello.', []), ('The robots do supercalender hides, wave hello.', []), ('Do not grab the block, wave or supercalender the wall, stand up.', []), ('The robots often supercalender seams, wave hello.', []), ('The robots together supercalender seams, wave hello.', [])])
def test_supercalender_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
