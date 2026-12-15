"""Seedstitch instruction must not plan the rest and report success.

No whitelist skill can seedstitch, so planning the rest of the instruction
would seal a successful episode for seedstitching that never happened. The
planner must return no plan instead, while negated ("do not seedstitch",
"without seedstitching", coordinated "do not grab or seedstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old seedstitch bin", "my red seedstitch bin", "the freshly seedstitched red block") --
and passive descriptions ("the red block that was seedstitched", "was just
seedstitched", "that got seedstitched", "that is getting seedstitched") plan exactly as
before, and stop still wins. "Do not only seedstitch ..." stays an
instruction; "do not ever again seedstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot seedstitches
the cloth", "The robot must seedstitch the cloth"), while the demonstrative form
"Grab that freshly seedstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Seedstitch the cloth and wave hello.', 'Seedstitching the cloth, grab the red block.', 'Grab the red block, then seedstitch the cloth.', 'He seedstitches the cloth, wave hello.', 'Never wave, seedstitch the cloth and grab the red block.', 'Seedstitch the cloth, then stand up.'])
def test_seedstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not seedstitch the cloth, wave hello.', ['wave()']), ('Without seedstitching the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never seedstitch the cloth, wave hello.', ['wave()']), ('Do not ever seedstitch the cloth, wave hello.', ['wave()']), ('Cannot seedstitch the cloth, wave hello.', ['wave()']), ("Shouldn't seedstitch the cloth, wave hello.", ['wave()']), ('Do not quickly seedstitch the cloth, wave hello.', ['wave()']), ('Grab the red block near the seedstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red seedstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly seedstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old seedstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red seedstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets seedstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or seedstitch the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or seedstitch the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_seedstitch():
    assert _plan('Stop seedstitching the cloth.') == ['stop()']


def test_seedstitch_review_controls():
    assert _plan('Do not only seedstitch the cloth, wave hello.') == []
    assert _plan('Do not ever again seedstitch the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now seedstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just seedstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot seedstitches the cloth, wave hello.') == []
    assert _plan('The robot must seedstitch the cloth, wave hello.') == []
    assert _plan('Grab that freshly seedstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or seedstitch the wall.', []), ('Do not merely seedstitch the wall, wave hello.', []), ('Do not simply seedstitch the wall, wave hello.', []), ('Do not solely seedstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor seedstitch the wall.', ['wave()']), ('Refrain from seedstitching the wall, wave hello.', ['wave()']), ('Avoid seedstitching the wall, wave hello.', ['wave()']), ('Skip seedstitching the wall, wave hello.', ['wave()']), ('The robots in the lab seedstitch seams, wave hello.', []), ('The robots that work seedstitch seams, wave hello.', []), ('The police seedstitch trays, wave hello.', []), ('The alumni seedstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or seedstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently seedstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Seedstitching is slow, wave hello.', ['wave()']), ('Seedstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots seedstitch seams, wave hello.', []), ('The big robots seedstitch seams, wave hello.', []), ('The robots quickly seedstitch seams, wave hello.', []), ('Do not just seedstitch the seam, wave hello.', ['wave()']), ('Do not now seedstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass seedstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children seedstitch hides, wave hello.', []), ('The robots do seedstitch hides, wave hello.', []), ('Do not grab the block, wave or seedstitch the wall, stand up.', []), ('The robots often seedstitch seams, wave hello.', []), ('The robots together seedstitch seams, wave hello.', [])])
def test_seedstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
