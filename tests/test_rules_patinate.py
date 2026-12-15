"""Patinate instruction must not plan the rest and report success.

No whitelist skill can patinate, so planning the rest of the instruction
would seal a successful episode for patinating that never happened. The
planner must return no plan instead, while negated ("do not patinate",
"without patinating", coordinated "do not grab or patinate"), noun/adjective
uses -- including modified and compound ones ("the red shiny new
patinate bin", "my red patinate bin", "the freshly patinated red block") --
and passive descriptions ("the red block that was patinated", "was just
patinated", "that got patinated", "that is getting patinated") plan exactly as
before, and stop still wins. "Do not only patinate ..." stays an
instruction; "do not ever again patinate ..." does not.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Patinate the bronze and wave hello.', 'Patinating the bronze, grab the red block.', 'Grab the red block, then patinate the bronze.', 'He patinates the bronze, wave hello.', 'Never wave, patinate the bronze and grab the red block.', 'Patinate the bronze, then stand up.'])
def test_patinate_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not patinate the bronze, wave hello.', ['wave()']), ('Without patinating the bronze, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never patinate the bronze, wave hello.', ['wave()']), ('Do not ever patinate the bronze, wave hello.', ['wave()']), ('Cannot patinate the bronze, wave hello.', ['wave()']), ("Shouldn't patinate the bronze, wave hello.", ['wave()']), ('Do not quickly patinate the bronze, wave hello.', ['wave()']), ('Grab the red block near the patinate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red patinate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly patinated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new patinate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red patinate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was patinated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly patinated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got patinated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets patinated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting patinated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or patinate the bronze, stand up.', ['stand_up()']), ('Do not grab the big red block or patinate the bronze, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_patinate():
    assert _plan('Stop patinating the bronze.') == ['stop()']


def test_patinate_review_controls():
    assert _plan('Do not only patinate the bronze, wave hello.') == []
    assert _plan('Do not ever again patinate the bronze, wave hello.') == ['wave()']
    assert _plan('Grab the red block near the red shiny new bright patinate bin.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that is now patinated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just patinated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that got patinated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Never again patinate the bronze, wave hello.') == ['wave()']


@pytest.mark.parametrize("text,expected", [('The robot patinates the panel, wave hello.', []), ('The robot must patinate the panel, wave hello.', []), ('My robot patinates the panel, wave hello.', []), ('Grab that freshly patinated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again patinate the panel, wave hello.', ['wave()']), ('Do not only patinate the panel, wave hello.', []), ('Grab the red block near the big shiny new red patinate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just patinated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now patinated.', ['walk_toward(target=red_block)', 'grab()'])])
def test_patinate_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('The robots patinate seams, wave hello.', []), ('The big robots patinate seams, wave hello.', []), ('The robots quickly patinate seams, wave hello.', []), ('Do not just patinate the seam, wave hello.', ['wave()']), ('Do not now patinate the seam, wave hello.', ['wave()']), ('Grab the red block near the glass patinate bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_patinate_plural_subject_and_just_negation_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or patinate the wall.', []), ('Do not merely patinate the wall, wave hello.', []), ('Do not simply patinate the wall, wave hello.', []), ('Do not grab or patinate the wall, wave hello.', ['wave()']), ('Do not grab the big red block or patinate the wall, wave hello.', ['wave()']), ('The robots patinate seams, wave hello.', []), ('The big robots patinate seams, wave hello.', []), ('The robots quickly patinate seams, wave hello.', []), ('Do not just patinate the seam, wave hello.', ['wave()']), ('Do not now patinate the seam, wave hello.', ['wave()']), ('Grab the red block near the glass patinate bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_patinate_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
