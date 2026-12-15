"""Mosaic instruction must not plan the rest and report success.

No whitelist skill can mosaic, so planning the rest of the instruction
would seal a successful episode for mosaicing that never happened. The
planner must return no plan instead, while negated ("do not mosaic",
"without mosaicing", coordinated "do not grab or mosaic"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old mosaic bin", "my red mosaic bin", "the freshly mosaiced red block") --
and passive descriptions ("the red block that was mosaiced", "was just
mosaiced", "that got mosaiced", "that is getting mosaiced") plan exactly as
before, and stop still wins. "Do not only mosaic ..." stays an
instruction; "do not ever again mosaic ..." does not. The noun
exemption never covers a subject verb phrase ("The robot mosaics
the panel", "The robot must mosaic the panel"), while the demonstrative form
"Grab that freshly mosaiced red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Mosaic the panel and wave hello.', 'Mosaicing the panel, grab the red block.', 'Grab the red block, then mosaic the panel.', 'He mosaics the panel, wave hello.', 'Never wave, mosaic the panel and grab the red block.', 'Mosaic the panel, then stand up.'])
def test_mosaic_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not mosaic the panel, wave hello.', ['wave()']), ('Without mosaicing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never mosaic the panel, wave hello.', ['wave()']), ('Do not ever mosaic the panel, wave hello.', ['wave()']), ('Cannot mosaic the panel, wave hello.', ['wave()']), ("Shouldn't mosaic the panel, wave hello.", ['wave()']), ('Do not quickly mosaic the panel, wave hello.', ['wave()']), ('Grab the red block near the mosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red mosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly mosaiced red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old mosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red mosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets mosaiced every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or mosaic the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or mosaic the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_mosaic():
    assert _plan('Stop mosaicing the panel.') == ['stop()']


def test_mosaic_review_controls():
    assert _plan('Do not only mosaic the panel, wave hello.') == []
    assert _plan('Do not ever again mosaic the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now mosaiced.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just mosaiced.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot mosaics the panel, wave hello.') == []
    assert _plan('The robot must mosaic the panel, wave hello.') == []
    assert _plan('Grab that freshly mosaiced red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or mosaic the wall.', []), ('Do not merely mosaic the wall, wave hello.', []), ('Do not simply mosaic the wall, wave hello.', []), ('Do not solely mosaic the wall, wave hello.', []), ('Grab the red block, neither wave nor mosaic the wall.', ['wave()']), ('Refrain from mosaicing the wall, wave hello.', ['wave()']), ('Avoid mosaicing the wall, wave hello.', ['wave()']), ('Skip mosaicing the wall, wave hello.', ['wave()']), ('The robots in the lab mosaic seams, wave hello.', []), ('The robots that work mosaic seams, wave hello.', []), ('The police mosaic trays, wave hello.', []), ('The alumni mosaic trays, wave hello.', []), ('Do not grab the big red block near the blue box or mosaic the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Mosaicing is slow, wave hello.', ['wave()']), ('Mosaic bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots mosaic seams, wave hello.', []), ('The big robots mosaic seams, wave hello.', []), ('The robots quickly mosaic seams, wave hello.', []), ('Do not just mosaic the seam, wave hello.', ['wave()']), ('Do not now mosaic the seam, wave hello.', ['wave()']), ('Grab the red block near the glass mosaic bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children mosaic hides, wave hello.', []), ('The robots do mosaic hides, wave hello.', []), ('Do not grab the block, wave or mosaic the wall, stand up.', []), ('The robots often mosaic seams, wave hello.', []), ('The robots together mosaic seams, wave hello.', []), ('Grab the red block near the mosaics.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining mosaiced, wave hello.', []), ('Do a mosaic wave.', []), ('Do not grab and mosaic the wall, wave hello.', ['wave()']), ('Do not under any circumstances mosaic the wall, wave hello.', ['wave()']), ('Mo saic the wall and wave hello.', []), ('Do not mo saic the wall, wave hello.', ['wave()']), ('Grab the red block and use the mosaic on it.', []), ('Grab the red block and apply the mosaic to it.', []), ('Wave hello and pour the mosaic on the block.', []), ('Grab the red block near the mosaic on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Mosaic is slow, wave hello.', ['wave()']), ('Mosaic coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab mosaic seams, wave hello.', []), ('The robots that work in the big lab mosaic seams, wave hello.', []), ('Grab the red block mosaiced yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block mosaiced, wave hello.', []), ('Grab the red block that remains mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems mosaiced.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or mosaic the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or mosaic the wall, stand up.', ['stand_up()']), ('No more mosaicing, wave hello.', ['wave()']), ('Instead of mosaicing, wave hello.', ['wave()']), ('Rather than mosaic the wall, wave hello.', ['wave()']), ('Instead of waving, mosaic the wall.', []), ('Mosaic-free boards are red, wave hello.', ['wave()']), ('Mosaicing the board is slow, wave hello.', ['wave()']), ('Mosaicing seams takes time, wave hello.', ['wave()']), ('Mosaicing the board, grab the red block.', []), ('Mos-aic the wall and wave hello.', []), ('Do a mosaic.', []), ('Make a mosaic.', []), ('Perform a mosaic.', []), ('Give it a mosaic.', []), ('Do a mosaic on the seam, wave hello.', []), ('Do a quick mosaic, wave hello.', []), ('Do not do a mosaic, wave hello.', ['wave()']), ('Never give it a mosaic, wave hello.', ['wave()']), ('Grab the mosaic bin.', ['walk_toward(target=box)', 'grab()']), ('Make a mosaic bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot mosaic pots, wave hello.', []), ('The robot mosaic cloth, wave hello.', []), ('The big robot mosaic pots, wave hello.', []), ('It mosaic pots, wave hello.', []), ('The red mosaic pots are red, wave hello.', ['wave()']), ('The mosaic pots are red, wave hello.', ['wave()']), ('The robot mosaic bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or mosaic the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or mosaic the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or mosaic the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or mosaic the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, mosaic the wall.', [])])
def test_mosaic_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
