"""Flatfell instruction must not plan the rest and report success.

No whitelist skill can flatfell, so planning the rest of the instruction
would seal a successful episode for flatfelling that never happened. The
planner must return no plan instead, while negated ("do not flatfell",
"without flatfelling", coordinated "do not grab or flatfell"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old flatfell bin", "my red flatfell bin", "the freshly flatfelled red block") --
and passive descriptions ("the red block that was flatfelled", "was just
flatfelled", "that got flatfelled", "that is getting flatfelled") plan exactly as
before, and stop still wins. "Do not only flatfell ..." stays an
instruction; "do not ever again flatfell ..." does not. The noun
exemption never covers a subject verb phrase ("The robot flatfells
the seam", "The robot must flatfell the seam"), while the demonstrative form
"Grab that freshly flatfelled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Flatfell the seam and wave hello.', 'Flatfelling the seam, grab the red block.', 'Grab the red block, then flatfell the seam.', 'He flatfells the seam, wave hello.', 'Never wave, flatfell the seam and grab the red block.', 'Flatfell the seam, then stand up.'])
def test_flatfell_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not flatfell the seam, wave hello.', ['wave()']), ('Without flatfelling the seam, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never flatfell the seam, wave hello.', ['wave()']), ('Do not ever flatfell the seam, wave hello.', ['wave()']), ('Cannot flatfell the seam, wave hello.', ['wave()']), ("Shouldn't flatfell the seam, wave hello.", ['wave()']), ('Do not quickly flatfell the seam, wave hello.', ['wave()']), ('Grab the red block near the flatfell bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red flatfell bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly flatfelled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old flatfell bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red flatfell bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets flatfelled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or flatfell the seam, stand up.', ['stand_up()']), ('Do not grab the big red block or flatfell the seam, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_flatfell():
    assert _plan('Stop flatfelling the seam.') == ['stop()']


def test_flatfell_review_controls():
    assert _plan('Do not only flatfell the seam, wave hello.') == []
    assert _plan('Do not ever again flatfell the seam, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now flatfelled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just flatfelled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot flatfells the seam, wave hello.') == []
    assert _plan('The robot must flatfell the seam, wave hello.') == []
    assert _plan('Grab that freshly flatfelled red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or flatfell the wall.', []), ('Do not merely flatfell the wall, wave hello.', []), ('Do not simply flatfell the wall, wave hello.', []), ('Do not solely flatfell the wall, wave hello.', []), ('Grab the red block, neither wave nor flatfell the wall.', ['wave()']), ('Refrain from flatfelling the wall, wave hello.', ['wave()']), ('Avoid flatfelling the wall, wave hello.', ['wave()']), ('Skip flatfelling the wall, wave hello.', ['wave()']), ('The robots in the lab flatfell seams, wave hello.', []), ('The robots that work flatfell seams, wave hello.', []), ('The police flatfell trays, wave hello.', []), ('The alumni flatfell trays, wave hello.', []), ('Do not grab the big red block near the blue box or flatfell the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently flatfelled.', ['walk_toward(target=red_block)', 'grab()']), ('Flatfelling is slow, wave hello.', ['wave()']), ('Flatfell bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots flatfell seams, wave hello.', []), ('The big robots flatfell seams, wave hello.', []), ('The robots quickly flatfell seams, wave hello.', []), ('Do not just flatfell the seam, wave hello.', ['wave()']), ('Do not now flatfell the seam, wave hello.', ['wave()']), ('Grab the red block near the glass flatfell bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children flatfell hides, wave hello.', []), ('The robots do flatfell hides, wave hello.', []), ('Do not grab the block, wave or flatfell the wall, stand up.', []), ('The robots often flatfell seams, wave hello.', []), ('The robots together flatfell seams, wave hello.', [])])
def test_flatfell_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
