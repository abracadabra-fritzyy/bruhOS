"""Ikat instruction must not plan the rest and report success.

No whitelist skill can ikat, so planning the rest of the instruction
would seal a successful episode for ikating that never happened. The
planner must return no plan instead, while negated ("do not ikat",
"without ikating", coordinated "do not grab or ikat"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ikat bin", "my red ikat bin", "the freshly ikated red block") --
and passive descriptions ("the red block that was ikated", "was just
ikated", "that got ikated", "that is getting ikated") plan exactly as
before, and stop still wins. "Do not only ikat ..." stays an
instruction; "do not ever again ikat ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ikats
the cloth", "The robot must ikat the cloth"), while the demonstrative form
"Grab that freshly ikated red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ikat the cloth and wave hello.', 'Ikating the cloth, grab the red block.', 'Grab the red block, then ikat the cloth.', 'He ikats the cloth, wave hello.', 'Never wave, ikat the cloth and grab the red block.', 'Ikat the cloth, then stand up.'])
def test_ikat_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ikat the cloth, wave hello.', ['wave()']), ('Without ikating the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ikat the cloth, wave hello.', ['wave()']), ('Do not ever ikat the cloth, wave hello.', ['wave()']), ('Cannot ikat the cloth, wave hello.', ['wave()']), ("Shouldn't ikat the cloth, wave hello.", ['wave()']), ('Do not quickly ikat the cloth, wave hello.', ['wave()']), ('Grab the red block near the ikat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ikat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ikated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ikat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ikat bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ikated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ikat the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or ikat the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ikat():
    assert _plan('Stop ikating the cloth.') == ['stop()']


def test_ikat_review_controls():
    assert _plan('Do not only ikat the cloth, wave hello.') == []
    assert _plan('Do not ever again ikat the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ikated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ikated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ikats the cloth, wave hello.') == []
    assert _plan('The robot must ikat the cloth, wave hello.') == []
    assert _plan('Grab that freshly ikated red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ikat the wall.', []), ('Do not merely ikat the wall, wave hello.', []), ('Do not simply ikat the wall, wave hello.', []), ('Do not solely ikat the wall, wave hello.', []), ('Grab the red block, neither wave nor ikat the wall.', ['wave()']), ('Refrain from ikating the wall, wave hello.', ['wave()']), ('Avoid ikating the wall, wave hello.', ['wave()']), ('Skip ikating the wall, wave hello.', ['wave()']), ('The robots in the lab ikat seams, wave hello.', []), ('The robots that work ikat seams, wave hello.', []), ('The police ikat trays, wave hello.', []), ('The alumni ikat trays, wave hello.', []), ('Do not grab the big red block near the blue box or ikat the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ikated.', ['walk_toward(target=red_block)', 'grab()']), ('Ikating is slow, wave hello.', ['wave()']), ('Ikat bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ikat seams, wave hello.', []), ('The big robots ikat seams, wave hello.', []), ('The robots quickly ikat seams, wave hello.', []), ('Do not just ikat the seam, wave hello.', ['wave()']), ('Do not now ikat the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ikat bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ikat hides, wave hello.', []), ('The robots do ikat hides, wave hello.', []), ('Do not grab the block, wave or ikat the wall, stand up.', []), ('The robots often ikat seams, wave hello.', []), ('The robots together ikat seams, wave hello.', [])])
def test_ikat_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
