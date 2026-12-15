"""Blanketstitch instruction must not plan the rest and report success.

No whitelist skill can blanketstitch, so planning the rest of the instruction
would seal a successful episode for blanketstitching that never happened. The
planner must return no plan instead, while negated ("do not blanketstitch",
"without blanketstitching", coordinated "do not grab or blanketstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old blanketstitch bin", "my red blanketstitch bin", "the freshly blanketstitched red block") --
and passive descriptions ("the red block that was blanketstitched", "was just
blanketstitched", "that got blanketstitched", "that is getting blanketstitched") plan exactly as
before, and stop still wins. "Do not only blanketstitch ..." stays an
instruction; "do not ever again blanketstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot blanketstitches
the edge", "The robot must blanketstitch the edge"), while the demonstrative form
"Grab that freshly blanketstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Blanketstitch the edge and wave hello.', 'Blanketstitching the edge, grab the red block.', 'Grab the red block, then blanketstitch the edge.', 'He blanketstitches the edge, wave hello.', 'Never wave, blanketstitch the edge and grab the red block.', 'Blanketstitch the edge, then stand up.'])
def test_blanketstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not blanketstitch the edge, wave hello.', ['wave()']), ('Without blanketstitching the edge, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never blanketstitch the edge, wave hello.', ['wave()']), ('Do not ever blanketstitch the edge, wave hello.', ['wave()']), ('Cannot blanketstitch the edge, wave hello.', ['wave()']), ("Shouldn't blanketstitch the edge, wave hello.", ['wave()']), ('Do not quickly blanketstitch the edge, wave hello.', ['wave()']), ('Grab the red block near the blanketstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red blanketstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly blanketstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old blanketstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red blanketstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets blanketstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or blanketstitch the edge, stand up.', ['stand_up()']), ('Do not grab the big red block or blanketstitch the edge, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_blanketstitch():
    assert _plan('Stop blanketstitching the edge.') == ['stop()']


def test_blanketstitch_review_controls():
    assert _plan('Do not only blanketstitch the edge, wave hello.') == []
    assert _plan('Do not ever again blanketstitch the edge, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now blanketstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just blanketstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot blanketstitches the edge, wave hello.') == []
    assert _plan('The robot must blanketstitch the edge, wave hello.') == []
    assert _plan('Grab that freshly blanketstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or blanketstitch the wall.', []), ('Do not merely blanketstitch the wall, wave hello.', []), ('Do not simply blanketstitch the wall, wave hello.', []), ('Do not solely blanketstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor blanketstitch the wall.', ['wave()']), ('Refrain from blanketstitching the wall, wave hello.', ['wave()']), ('Avoid blanketstitching the wall, wave hello.', ['wave()']), ('Skip blanketstitching the wall, wave hello.', ['wave()']), ('The robots in the lab blanketstitch seams, wave hello.', []), ('The robots that work blanketstitch seams, wave hello.', []), ('The police blanketstitch trays, wave hello.', []), ('The alumni blanketstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or blanketstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently blanketstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Blanketstitching is slow, wave hello.', ['wave()']), ('Blanketstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots blanketstitch seams, wave hello.', []), ('The big robots blanketstitch seams, wave hello.', []), ('The robots quickly blanketstitch seams, wave hello.', []), ('Do not just blanketstitch the seam, wave hello.', ['wave()']), ('Do not now blanketstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass blanketstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children blanketstitch hides, wave hello.', []), ('The robots do blanketstitch hides, wave hello.', []), ('Do not grab the block, wave or blanketstitch the wall, stand up.', []), ('The robots often blanketstitch seams, wave hello.', []), ('The robots together blanketstitch seams, wave hello.', [])])
def test_blanketstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
