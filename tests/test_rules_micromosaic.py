"""Micromosaic instruction must not plan the rest and report success.

No whitelist skill can micromosaic, so planning the rest of the instruction
would seal a successful episode for micromosaicing that never happened. The
planner must return no plan instead, while negated ("do not micromosaic",
"without micromosaicing", coordinated "do not grab or micromosaic"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old micromosaic bin", "my red micromosaic bin", "the freshly micromosaiced red block") --
and passive descriptions ("the red block that was micromosaiced", "was just
micromosaiced", "that got micromosaiced", "that is getting micromosaiced") plan exactly as
before, and stop still wins. "Do not only micromosaic ..." stays an
instruction; "do not ever again micromosaic ..." does not. The noun
exemption never covers a subject verb phrase ("The robot micromosaics
the panel", "The robot must micromosaic the panel"), while the demonstrative form
"Grab that freshly micromosaiced red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Micromosaic the panel and wave hello.', 'Micromosaicing the panel, grab the red block.', 'Grab the red block, then micromosaic the panel.', 'He micromosaics the panel, wave hello.', 'Never wave, micromosaic the panel and grab the red block.', 'Micromosaic the panel, then stand up.'])
def test_micromosaic_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not micromosaic the panel, wave hello.', ['wave()']), ('Without micromosaicing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never micromosaic the panel, wave hello.', ['wave()']), ('Do not ever micromosaic the panel, wave hello.', ['wave()']), ('Cannot micromosaic the panel, wave hello.', ['wave()']), ("Shouldn't micromosaic the panel, wave hello.", ['wave()']), ('Do not quickly micromosaic the panel, wave hello.', ['wave()']), ('Grab the red block near the micromosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red micromosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly micromosaiced red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old micromosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red micromosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets micromosaiced every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or micromosaic the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or micromosaic the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_micromosaic():
    assert _plan('Stop micromosaicing the panel.') == ['stop()']


def test_micromosaic_review_controls():
    assert _plan('Do not only micromosaic the panel, wave hello.') == []
    assert _plan('Do not ever again micromosaic the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now micromosaiced.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just micromosaiced.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot micromosaics the panel, wave hello.') == []
    assert _plan('The robot must micromosaic the panel, wave hello.') == []
    assert _plan('Grab that freshly micromosaiced red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or micromosaic the wall.', []), ('Do not merely micromosaic the wall, wave hello.', []), ('Do not simply micromosaic the wall, wave hello.', []), ('Do not solely micromosaic the wall, wave hello.', []), ('Grab the red block, neither wave nor micromosaic the wall.', ['wave()']), ('Refrain from micromosaicing the wall, wave hello.', ['wave()']), ('Avoid micromosaicing the wall, wave hello.', ['wave()']), ('Skip micromosaicing the wall, wave hello.', ['wave()']), ('The robots in the lab micromosaic seams, wave hello.', []), ('The robots that work micromosaic seams, wave hello.', []), ('The police micromosaic trays, wave hello.', []), ('The alumni micromosaic trays, wave hello.', []), ('Do not grab the big red block near the blue box or micromosaic the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Micromosaicing is slow, wave hello.', ['wave()']), ('Micromosaic bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots micromosaic seams, wave hello.', []), ('The big robots micromosaic seams, wave hello.', []), ('The robots quickly micromosaic seams, wave hello.', []), ('Do not just micromosaic the seam, wave hello.', ['wave()']), ('Do not now micromosaic the seam, wave hello.', ['wave()']), ('Grab the red block near the glass micromosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children micromosaic hides, wave hello.', []), ('The robots do micromosaic hides, wave hello.', []), ('Do not grab the block, wave or micromosaic the wall, stand up.', []), ('The robots often micromosaic seams, wave hello.', []), ('The robots together micromosaic seams, wave hello.', []), ('Grab the red block near the micromosaics.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining micromosaiced, wave hello.', []), ('Do a micromosaic wave.', []), ('Do not grab and micromosaic the wall, wave hello.', ['wave()']), ('Do not under any circumstances micromosaic the wall, wave hello.', ['wave()']), ('Mi cromosaic the wall and wave hello.', []), ('Do not mi cromosaic the wall, wave hello.', ['wave()']), ('Grab the red block and use the micromosaic on it.', []), ('Grab the red block and apply the micromosaic to it.', []), ('Wave hello and pour the micromosaic on the block.', []), ('Grab the red block near the micromosaic on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Micromosaic is slow, wave hello.', ['wave()']), ('Micromosaic coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab micromosaic seams, wave hello.', []), ('The robots that work in the big lab micromosaic seams, wave hello.', []), ('Grab the red block micromosaiced yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block micromosaiced, wave hello.', []), ('Grab the red block that remains micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems micromosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or micromosaic the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or micromosaic the wall, stand up.', ['stand_up()']), ('No more micromosaicing, wave hello.', ['wave()']), ('Instead of micromosaicing, wave hello.', ['wave()']), ('Rather than micromosaic the wall, wave hello.', ['wave()']), ('Instead of waving, micromosaic the wall.', []), ('Micromosaic-free boards are red, wave hello.', ['wave()']), ('Micromosaicing the board is slow, wave hello.', ['wave()']), ('Micromosaicing seams takes time, wave hello.', ['wave()']), ('Micromosaicing the board, grab the red block.', []), ('Mic-romosaic the wall and wave hello.', []), ('Do a micromosaic.', []), ('Make a micromosaic.', []), ('Perform a micromosaic.', []), ('Give it a micromosaic.', []), ('Do a micromosaic on the seam, wave hello.', []), ('Do a quick micromosaic, wave hello.', []), ('Do not do a micromosaic, wave hello.', ['wave()']), ('Never give it a micromosaic, wave hello.', ['wave()']), ('Grab the micromosaic bin.', ['walk_toward(target=box)', 'grab()']), ('Make a micromosaic bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot micromosaic pots, wave hello.', []), ('The robot micromosaic cloth, wave hello.', []), ('The big robot micromosaic pots, wave hello.', []), ('It micromosaic pots, wave hello.', []), ('The red micromosaic pots are red, wave hello.', ['wave()']), ('The micromosaic pots are red, wave hello.', ['wave()']), ('The robot micromosaic bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or micromosaic the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or micromosaic the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or micromosaic the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or micromosaic the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, micromosaic the wall.', [])])
def test_micromosaic_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
