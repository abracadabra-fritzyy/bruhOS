"""Edgepaint instruction must not plan the rest and report success.

No whitelist skill can edgepaint, so planning the rest of the instruction
would seal a successful episode for edgepainting that never happened. The
planner must return no plan instead, while negated ("do not edgepaint",
"without edgepainting", coordinated "do not grab or edgepaint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old edgepaint bin", "my red edgepaint bin", "the freshly edgepainted red block") --
and passive descriptions ("the red block that was edgepainted", "was just
edgepainted", "that got edgepainted", "that is getting edgepainted") plan exactly as
before, and stop still wins. "Do not only edgepaint ..." stays an
instruction; "do not ever again edgepaint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot edgepaints
the leather", "The robot must edgepaint the leather"), while the demonstrative form
"Grab that freshly edgepainted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Edgepaint the leather and wave hello.', 'Edgepainting the leather, grab the red block.', 'Grab the red block, then edgepaint the leather.', 'He edgepaints the leather, wave hello.', 'Never wave, edgepaint the leather and grab the red block.', 'Edgepaint the leather, then stand up.'])
def test_edgepaint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not edgepaint the leather, wave hello.', ['wave()']), ('Without edgepainting the leather, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never edgepaint the leather, wave hello.', ['wave()']), ('Do not ever edgepaint the leather, wave hello.', ['wave()']), ('Cannot edgepaint the leather, wave hello.', ['wave()']), ("Shouldn't edgepaint the leather, wave hello.", ['wave()']), ('Do not quickly edgepaint the leather, wave hello.', ['wave()']), ('Grab the red block near the edgepaint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red edgepaint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly edgepainted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old edgepaint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red edgepaint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets edgepainted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or edgepaint the leather, stand up.', ['stand_up()']), ('Do not grab the big red block or edgepaint the leather, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_edgepaint():
    assert _plan('Stop edgepainting the leather.') == ['stop()']


def test_edgepaint_review_controls():
    assert _plan('Do not only edgepaint the leather, wave hello.') == []
    assert _plan('Do not ever again edgepaint the leather, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now edgepainted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just edgepainted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot edgepaints the leather, wave hello.') == []
    assert _plan('The robot must edgepaint the leather, wave hello.') == []
    assert _plan('Grab that freshly edgepainted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or edgepaint the wall.', []), ('Do not merely edgepaint the wall, wave hello.', []), ('Do not simply edgepaint the wall, wave hello.', []), ('Do not solely edgepaint the wall, wave hello.', []), ('Grab the red block, neither wave nor edgepaint the wall.', ['wave()']), ('Refrain from edgepainting the wall, wave hello.', ['wave()']), ('Avoid edgepainting the wall, wave hello.', ['wave()']), ('Skip edgepainting the wall, wave hello.', ['wave()']), ('The robots in the lab edgepaint seams, wave hello.', []), ('The robots that work edgepaint seams, wave hello.', []), ('The police edgepaint trays, wave hello.', []), ('The alumni edgepaint trays, wave hello.', []), ('Do not grab the big red block near the blue box or edgepaint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently edgepainted.', ['walk_toward(target=red_block)', 'grab()']), ('Edgepainting is slow, wave hello.', ['wave()']), ('Edgepaint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots edgepaint seams, wave hello.', []), ('The big robots edgepaint seams, wave hello.', []), ('The robots quickly edgepaint seams, wave hello.', []), ('Do not just edgepaint the seam, wave hello.', ['wave()']), ('Do not now edgepaint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass edgepaint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children edgepaint hides, wave hello.', []), ('The robots do edgepaint hides, wave hello.', []), ('Do not grab the block, wave or edgepaint the wall, stand up.', []), ('The robots often edgepaint seams, wave hello.', []), ('The robots together edgepaint seams, wave hello.', [])])
def test_edgepaint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
