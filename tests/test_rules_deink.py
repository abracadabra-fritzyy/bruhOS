"""Deink instruction must not plan the rest and report success.

No whitelist skill can deink, so planning the rest of the instruction
would seal a successful episode for deinking that never happened. The
planner must return no plan instead, while negated ("do not deink",
"without deinking", coordinated "do not grab or deink"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old deink bin", "my red deink bin", "the freshly deinked red block") --
and passive descriptions ("the red block that was deinked", "was just
deinked", "that got deinked", "that is getting deinked") plan exactly as
before, and stop still wins. "Do not only deink ..." stays an
instruction; "do not ever again deink ..." does not. The noun
exemption never covers a subject verb phrase ("The robot deinks
the pulp", "The robot must deink the pulp"), while the demonstrative form
"Grab that freshly deinked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Deink the pulp and wave hello.', 'Deinking the pulp, grab the red block.', 'Grab the red block, then deink the pulp.', 'He deinks the pulp, wave hello.', 'Never wave, deink the pulp and grab the red block.', 'Deink the pulp, then stand up.'])
def test_deink_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not deink the pulp, wave hello.', ['wave()']), ('Without deinking the pulp, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never deink the pulp, wave hello.', ['wave()']), ('Do not ever deink the pulp, wave hello.', ['wave()']), ('Cannot deink the pulp, wave hello.', ['wave()']), ("Shouldn't deink the pulp, wave hello.", ['wave()']), ('Do not quickly deink the pulp, wave hello.', ['wave()']), ('Grab the red block near the deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly deinked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was deinked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly deinked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got deinked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets deinked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting deinked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or deink the pulp, stand up.', ['stand_up()']), ('Do not grab the big red block or deink the pulp, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_deink():
    assert _plan('Stop deinking the pulp.') == ['stop()']


def test_deink_review_controls():
    assert _plan('Do not only deink the pulp, wave hello.') == []
    assert _plan('Do not ever again deink the pulp, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now deinked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just deinked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot deinks the pulp, wave hello.') == []
    assert _plan('The robot must deink the pulp, wave hello.') == []
    assert _plan('Grab that freshly deinked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or deink the wall.', []), ('Do not merely deink the wall, wave hello.', []), ('Do not simply deink the wall, wave hello.', []), ('Do not solely deink the wall, wave hello.', []), ('Do not grab or deink the wall, wave hello.', ['wave()']), ('Do not grab the big red block or deink the wall, wave hello.', ['wave()']), ('The robots deink seams, wave hello.', []), ('The big robots deink seams, wave hello.', []), ('The robots quickly deink seams, wave hello.', []), ('Do not just deink the seam, wave hello.', ['wave()']), ('Do not now deink the seam, wave hello.', ['wave()']), ('Grab the red block near the glass deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children deink hides, wave hello.', []), ('The robots do deink hides, wave hello.', []), ('Do not grab the block, wave or deink the wall, stand up.', [])])
def test_deink_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or deink the wall.', []), ('Do not merely deink the wall, wave hello.', []), ('Do not simply deink the wall, wave hello.', []), ('Do not solely deink the wall, wave hello.', []), ('Do not grab or deink the wall, wave hello.', ['wave()']), ('Do not grab the big red block or deink the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor deink the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from deinking the wall, wave hello.', ['wave()']), ('Avoid deinking the wall, wave hello.', ['wave()']), ('Skip deinking the wall, wave hello.', ['wave()']), ('The robots deink seams, wave hello.', []), ('The big robots deink seams, wave hello.', []), ('The robots quickly deink seams, wave hello.', []), ('Do not just deink the seam, wave hello.', ['wave()']), ('Do not now deink the seam, wave hello.', ['wave()']), ('Grab the red block near the glass deink bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children deink hides, wave hello.', []), ('The robots do deink hides, wave hello.', []), ('Do not grab the block, wave or deink the wall, stand up.', []), ('The robots often deink seams, wave hello.', []), ('The robots together deink seams, wave hello.', [])])
def test_deink_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
