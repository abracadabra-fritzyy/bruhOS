"""Jigger instruction must not plan the rest and report success.

No whitelist skill can jigger, so planning the rest of the instruction
would seal a successful episode for jiggering that never happened. The
planner must return no plan instead, while negated ("do not jigger",
"without jiggering", coordinated "do not grab or jigger"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old jigger bin", "my red jigger bin", "the freshly jiggered red block") --
and passive descriptions ("the red block that was jiggered", "was just
jiggered", "that got jiggered", "that is getting jiggered") plan exactly as
before, and stop still wins. "Do not only jigger ..." stays an
instruction; "do not ever again jigger ..." does not. The noun
exemption never covers a subject verb phrase ("The robot jiggers
the pot", "The robot must jigger the pot"), while the demonstrative form
"Grab that freshly jiggered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Jigger the pot and wave hello.', 'Jiggering the pot, grab the red block.', 'Grab the red block, then jigger the pot.', 'He jiggers the pot, wave hello.', 'Never wave, jigger the pot and grab the red block.', 'Jigger the pot, then stand up.'])
def test_jigger_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not jigger the pot, wave hello.', ['wave()']), ('Without jiggering the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never jigger the pot, wave hello.', ['wave()']), ('Do not ever jigger the pot, wave hello.', ['wave()']), ('Cannot jigger the pot, wave hello.', ['wave()']), ("Shouldn't jigger the pot, wave hello.", ['wave()']), ('Do not quickly jigger the pot, wave hello.', ['wave()']), ('Grab the red block near the jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly jiggered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was jiggered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly jiggered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got jiggered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets jiggered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting jiggered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or jigger the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or jigger the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_jigger():
    assert _plan('Stop jiggering the pot.') == ['stop()']


def test_jigger_review_controls():
    assert _plan('Do not only jigger the pot, wave hello.') == []
    assert _plan('Do not ever again jigger the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now jiggered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just jiggered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot jiggers the pot, wave hello.') == []
    assert _plan('The robot must jigger the pot, wave hello.') == []
    assert _plan('Grab that freshly jiggered red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or jigger the wall.', []), ('Do not merely jigger the wall, wave hello.', []), ('Do not simply jigger the wall, wave hello.', []), ('Do not solely jigger the wall, wave hello.', []), ('Do not grab or jigger the wall, wave hello.', ['wave()']), ('Do not grab the big red block or jigger the wall, wave hello.', ['wave()']), ('The robots jigger seams, wave hello.', []), ('The big robots jigger seams, wave hello.', []), ('The robots quickly jigger seams, wave hello.', []), ('Do not just jigger the seam, wave hello.', ['wave()']), ('Do not now jigger the seam, wave hello.', ['wave()']), ('Grab the red block near the glass jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children jigger hides, wave hello.', []), ('The robots do jigger hides, wave hello.', []), ('Do not grab the block, wave or jigger the wall, stand up.', [])])
def test_jigger_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or jigger the wall.', []), ('Do not merely jigger the wall, wave hello.', []), ('Do not simply jigger the wall, wave hello.', []), ('Do not solely jigger the wall, wave hello.', []), ('Do not grab or jigger the wall, wave hello.', ['wave()']), ('Do not grab the big red block or jigger the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor jigger the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from jiggering the wall, wave hello.', ['wave()']), ('Avoid jiggering the wall, wave hello.', ['wave()']), ('Skip jiggering the wall, wave hello.', ['wave()']), ('The robots jigger seams, wave hello.', []), ('The big robots jigger seams, wave hello.', []), ('The robots quickly jigger seams, wave hello.', []), ('Do not just jigger the seam, wave hello.', ['wave()']), ('Do not now jigger the seam, wave hello.', ['wave()']), ('Grab the red block near the glass jigger bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children jigger hides, wave hello.', []), ('The robots do jigger hides, wave hello.', []), ('Do not grab the block, wave or jigger the wall, stand up.', []), ('The robots often jigger seams, wave hello.', []), ('The robots together jigger seams, wave hello.', [])])
def test_jigger_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
