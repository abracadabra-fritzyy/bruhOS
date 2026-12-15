"""Curry instruction must not plan the rest and report success.

No whitelist skill can curry, so planning the rest of the instruction
would seal a successful episode for currying that never happened. The
planner must return no plan instead, while negated ("do not curry",
"without currying", coordinated "do not grab or curry"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old curry bin", "my red curry bin", "the freshly curried red block") --
and passive descriptions ("the red block that was curried", "was just
curried", "that got curried", "that is getting curried") plan exactly as
before, and stop still wins. "Do not only curry ..." stays an
instruction; "do not ever again curry ..." does not. The noun
exemption never covers a subject verb phrase ("The robot curries
the leather", "The robot must curry the leather"), while the demonstrative form
"Grab that freshly curried red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Curry the leather and wave hello.', 'Currying the leather, grab the red block.', 'Grab the red block, then curry the leather.', 'He curries the leather, wave hello.', 'Never wave, curry the leather and grab the red block.', 'Curry the leather, then stand up.'])
def test_curry_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not curry the leather, wave hello.', ['wave()']), ('Without currying the leather, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never curry the leather, wave hello.', ['wave()']), ('Do not ever curry the leather, wave hello.', ['wave()']), ('Cannot curry the leather, wave hello.', ['wave()']), ("Shouldn't curry the leather, wave hello.", ['wave()']), ('Do not quickly curry the leather, wave hello.', ['wave()']), ('Grab the red block near the curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly curried red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was curried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly curried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got curried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets curried every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting curried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or curry the leather, stand up.', ['stand_up()']), ('Do not grab the big red block or curry the leather, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_curry():
    assert _plan('Stop currying the leather.') == ['stop()']


def test_curry_review_controls():
    assert _plan('Do not only curry the leather, wave hello.') == []
    assert _plan('Do not ever again curry the leather, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now curried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just curried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot curries the leather, wave hello.') == []
    assert _plan('The robot must curry the leather, wave hello.') == []
    assert _plan('Grab that freshly curried red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or curry the wall.', []), ('Do not merely curry the wall, wave hello.', []), ('Do not simply curry the wall, wave hello.', []), ('Do not solely curry the wall, wave hello.', []), ('Do not grab or curry the wall, wave hello.', ['wave()']), ('Do not grab the big red block or curry the wall, wave hello.', ['wave()']), ('The robots curry seams, wave hello.', []), ('The big robots curry seams, wave hello.', []), ('The robots quickly curry seams, wave hello.', []), ('Do not just curry the seam, wave hello.', ['wave()']), ('Do not now curry the seam, wave hello.', ['wave()']), ('Grab the red block near the glass curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children curry hides, wave hello.', []), ('The robots do curry hides, wave hello.', []), ('Do not grab the block, wave or curry the wall, stand up.', [])])
def test_curry_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or curry the wall.', []), ('Do not merely curry the wall, wave hello.', []), ('Do not simply curry the wall, wave hello.', []), ('Do not solely curry the wall, wave hello.', []), ('Do not grab or curry the wall, wave hello.', ['wave()']), ('Do not grab the big red block or curry the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor curry the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from currying the wall, wave hello.', ['wave()']), ('Avoid currying the wall, wave hello.', ['wave()']), ('Skip currying the wall, wave hello.', ['wave()']), ('The robots curry seams, wave hello.', []), ('The big robots curry seams, wave hello.', []), ('The robots quickly curry seams, wave hello.', []), ('Do not just curry the seam, wave hello.', ['wave()']), ('Do not now curry the seam, wave hello.', ['wave()']), ('Grab the red block near the glass curry bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children curry hides, wave hello.', []), ('The robots do curry hides, wave hello.', []), ('Do not grab the block, wave or curry the wall, stand up.', []), ('The robots often curry seams, wave hello.', []), ('The robots together curry seams, wave hello.', [])])
def test_curry_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
