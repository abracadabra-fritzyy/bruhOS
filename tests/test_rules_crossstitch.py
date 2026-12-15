"""Crossstitch instruction must not plan the rest and report success.

No whitelist skill can crossstitch, so planning the rest of the instruction
would seal a successful episode for crossstitching that never happened. The
planner must return no plan instead, while negated ("do not crossstitch",
"without crossstitching", coordinated "do not grab or crossstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old crossstitch bin", "my red crossstitch bin", "the freshly crossstitched red block") --
and passive descriptions ("the red block that was crossstitched", "was just
crossstitched", "that got crossstitched", "that is getting crossstitched") plan exactly as
before, and stop still wins. "Do not only crossstitch ..." stays an
instruction; "do not ever again crossstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot crossstitches
the cloth", "The robot must crossstitch the cloth"), while the demonstrative form
"Grab that freshly crossstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Crossstitch the cloth and wave hello.', 'Crossstitching the cloth, grab the red block.', 'Grab the red block, then crossstitch the cloth.', 'He crossstitches the cloth, wave hello.', 'Never wave, crossstitch the cloth and grab the red block.', 'Crossstitch the cloth, then stand up.'])
def test_crossstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not crossstitch the cloth, wave hello.', ['wave()']), ('Without crossstitching the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never crossstitch the cloth, wave hello.', ['wave()']), ('Do not ever crossstitch the cloth, wave hello.', ['wave()']), ('Cannot crossstitch the cloth, wave hello.', ['wave()']), ("Shouldn't crossstitch the cloth, wave hello.", ['wave()']), ('Do not quickly crossstitch the cloth, wave hello.', ['wave()']), ('Grab the red block near the crossstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red crossstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly crossstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old crossstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red crossstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets crossstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or crossstitch the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or crossstitch the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_crossstitch():
    assert _plan('Stop crossstitching the cloth.') == ['stop()']


def test_crossstitch_review_controls():
    assert _plan('Do not only crossstitch the cloth, wave hello.') == []
    assert _plan('Do not ever again crossstitch the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now crossstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just crossstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot crossstitches the cloth, wave hello.') == []
    assert _plan('The robot must crossstitch the cloth, wave hello.') == []
    assert _plan('Grab that freshly crossstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or crossstitch the wall.', []), ('Do not merely crossstitch the wall, wave hello.', []), ('Do not simply crossstitch the wall, wave hello.', []), ('Do not solely crossstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor crossstitch the wall.', ['wave()']), ('Refrain from crossstitching the wall, wave hello.', ['wave()']), ('Avoid crossstitching the wall, wave hello.', ['wave()']), ('Skip crossstitching the wall, wave hello.', ['wave()']), ('The robots in the lab crossstitch seams, wave hello.', []), ('The robots that work crossstitch seams, wave hello.', []), ('The police crossstitch trays, wave hello.', []), ('The alumni crossstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or crossstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently crossstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Crossstitching is slow, wave hello.', ['wave()']), ('Crossstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots crossstitch seams, wave hello.', []), ('The big robots crossstitch seams, wave hello.', []), ('The robots quickly crossstitch seams, wave hello.', []), ('Do not just crossstitch the seam, wave hello.', ['wave()']), ('Do not now crossstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass crossstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children crossstitch hides, wave hello.', []), ('The robots do crossstitch hides, wave hello.', []), ('Do not grab the block, wave or crossstitch the wall, stand up.', []), ('The robots often crossstitch seams, wave hello.', []), ('The robots together crossstitch seams, wave hello.', [])])
def test_crossstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
