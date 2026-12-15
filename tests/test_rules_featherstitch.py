"""Featherstitch instruction must not plan the rest and report success.

No whitelist skill can featherstitch, so planning the rest of the instruction
would seal a successful episode for featherstitching that never happened. The
planner must return no plan instead, while negated ("do not featherstitch",
"without featherstitching", coordinated "do not grab or featherstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old featherstitch bin", "my red featherstitch bin", "the freshly featherstitched red block") --
and passive descriptions ("the red block that was featherstitched", "was just
featherstitched", "that got featherstitched", "that is getting featherstitched") plan exactly as
before, and stop still wins. "Do not only featherstitch ..." stays an
instruction; "do not ever again featherstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot featherstitches
the seam", "The robot must featherstitch the seam"), while the demonstrative form
"Grab that freshly featherstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Featherstitch the seam and wave hello.', 'Featherstitching the seam, grab the red block.', 'Grab the red block, then featherstitch the seam.', 'He featherstitches the seam, wave hello.', 'Never wave, featherstitch the seam and grab the red block.', 'Featherstitch the seam, then stand up.'])
def test_featherstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not featherstitch the seam, wave hello.', ['wave()']), ('Without featherstitching the seam, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never featherstitch the seam, wave hello.', ['wave()']), ('Do not ever featherstitch the seam, wave hello.', ['wave()']), ('Cannot featherstitch the seam, wave hello.', ['wave()']), ("Shouldn't featherstitch the seam, wave hello.", ['wave()']), ('Do not quickly featherstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the featherstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red featherstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly featherstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old featherstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red featherstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets featherstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or featherstitch the seam, stand up.', ['stand_up()']), ('Do not grab the big red block or featherstitch the seam, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_featherstitch():
    assert _plan('Stop featherstitching the seam.') == ['stop()']


def test_featherstitch_review_controls():
    assert _plan('Do not only featherstitch the seam, wave hello.') == []
    assert _plan('Do not ever again featherstitch the seam, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now featherstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just featherstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot featherstitches the seam, wave hello.') == []
    assert _plan('The robot must featherstitch the seam, wave hello.') == []
    assert _plan('Grab that freshly featherstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or featherstitch the wall.', []), ('Do not merely featherstitch the wall, wave hello.', []), ('Do not simply featherstitch the wall, wave hello.', []), ('Do not solely featherstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor featherstitch the wall.', ['wave()']), ('Refrain from featherstitching the wall, wave hello.', ['wave()']), ('Avoid featherstitching the wall, wave hello.', ['wave()']), ('Skip featherstitching the wall, wave hello.', ['wave()']), ('The robots in the lab featherstitch seams, wave hello.', []), ('The robots that work featherstitch seams, wave hello.', []), ('The police featherstitch trays, wave hello.', []), ('The alumni featherstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or featherstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently featherstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Featherstitching is slow, wave hello.', ['wave()']), ('Featherstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots featherstitch seams, wave hello.', []), ('The big robots featherstitch seams, wave hello.', []), ('The robots quickly featherstitch seams, wave hello.', []), ('Do not just featherstitch the seam, wave hello.', ['wave()']), ('Do not now featherstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass featherstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children featherstitch hides, wave hello.', []), ('The robots do featherstitch hides, wave hello.', []), ('Do not grab the block, wave or featherstitch the wall, stand up.', []), ('The robots often featherstitch seams, wave hello.', []), ('The robots together featherstitch seams, wave hello.', [])])
def test_featherstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
