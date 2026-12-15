"""Origami instruction must not plan the rest and report success.

No whitelist skill can origami, so planning the rest of the instruction
would seal a successful episode for origamiing that never happened. The
planner must return no plan instead, while negated ("do not origami",
"without origamiing", coordinated "do not grab or origami"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old origami bin", "my red origami bin", "the freshly origamied red block") --
and passive descriptions ("the red block that was origamied", "was just
origamied", "that got origamied", "that is getting origamied") plan exactly as
before, and stop still wins. "Do not only origami ..." stays an
instruction; "do not ever again origami ..." does not. The noun
exemption never covers a subject verb phrase ("The robot origamis
the sheet", "The robot must origami the sheet"), while the demonstrative form
"Grab that freshly origamied red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Origami the sheet and wave hello.', 'Origamiing the sheet, grab the red block.', 'Grab the red block, then origami the sheet.', 'He origamis the sheet, wave hello.', 'Never wave, origami the sheet and grab the red block.', 'Origami the sheet, then stand up.'])
def test_origami_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not origami the sheet, wave hello.', ['wave()']), ('Without origamiing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never origami the sheet, wave hello.', ['wave()']), ('Do not ever origami the sheet, wave hello.', ['wave()']), ('Cannot origami the sheet, wave hello.', ['wave()']), ("Shouldn't origami the sheet, wave hello.", ['wave()']), ('Do not quickly origami the sheet, wave hello.', ['wave()']), ('Grab the red block near the origami bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red origami bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly origamied red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old origami bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red origami bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets origamied every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or origami the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or origami the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_origami():
    assert _plan('Stop origamiing the sheet.') == ['stop()']


def test_origami_review_controls():
    assert _plan('Do not only origami the sheet, wave hello.') == []
    assert _plan('Do not ever again origami the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now origamied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just origamied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot origamis the sheet, wave hello.') == []
    assert _plan('The robot must origami the sheet, wave hello.') == []
    assert _plan('Grab that freshly origamied red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or origami the wall.', []), ('Do not merely origami the wall, wave hello.', []), ('Do not simply origami the wall, wave hello.', []), ('Do not solely origami the wall, wave hello.', []), ('Grab the red block, neither wave nor origami the wall.', ['wave()']), ('Refrain from origamiing the wall, wave hello.', ['wave()']), ('Avoid origamiing the wall, wave hello.', ['wave()']), ('Skip origamiing the wall, wave hello.', ['wave()']), ('The robots in the lab origami seams, wave hello.', []), ('The robots that work origami seams, wave hello.', []), ('The police origami trays, wave hello.', []), ('The alumni origami trays, wave hello.', []), ('Do not grab the big red block near the blue box or origami the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Origamiing is slow, wave hello.', ['wave()']), ('Origami bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots origami seams, wave hello.', []), ('The big robots origami seams, wave hello.', []), ('The robots quickly origami seams, wave hello.', []), ('Do not just origami the seam, wave hello.', ['wave()']), ('Do not now origami the seam, wave hello.', ['wave()']), ('Grab the red block near the glass origami bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children origami hides, wave hello.', []), ('The robots do origami hides, wave hello.', []), ('Do not grab the block, wave or origami the wall, stand up.', []), ('The robots often origami seams, wave hello.', []), ('The robots together origami seams, wave hello.', []), ('Grab the red block near the origamis.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining origamied, wave hello.', []), ('Do a origami wave.', []), ('Do not grab and origami the wall, wave hello.', ['wave()']), ('Do not under any circumstances origami the wall, wave hello.', ['wave()']), ('Or igami the wall and wave hello.', []), ('Do not or igami the wall, wave hello.', ['wave()']), ('Grab the red block and use the origami on it.', []), ('Grab the red block and apply the origami to it.', []), ('Wave hello and pour the origami on the block.', []), ('Grab the red block near the origami on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Origami is slow, wave hello.', ['wave()']), ('Origami coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab origami seams, wave hello.', []), ('The robots that work in the big lab origami seams, wave hello.', []), ('Grab the red block origamied yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block origamied, wave hello.', []), ('Grab the red block that remains origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems origamied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or origami the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or origami the wall, stand up.', ['stand_up()']), ('No more origamiing, wave hello.', ['wave()']), ('Instead of origamiing, wave hello.', ['wave()']), ('Rather than origami the wall, wave hello.', ['wave()']), ('Instead of waving, origami the wall.', []), ('Origami-free boards are red, wave hello.', ['wave()']), ('Origamiing the board is slow, wave hello.', ['wave()']), ('Origamiing seams takes time, wave hello.', ['wave()']), ('Origamiing the board, grab the red block.', []), ('Ori-gami the wall and wave hello.', []), ('Do a origami.', []), ('Make a origami.', []), ('Perform a origami.', []), ('Give it a origami.', []), ('Do a origami on the seam, wave hello.', []), ('Do a quick origami, wave hello.', []), ('Do not do a origami, wave hello.', ['wave()']), ('Never give it a origami, wave hello.', ['wave()']), ('Grab the origami bin.', ['walk_toward(target=box)', 'grab()']), ('Make a origami bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot origami pots, wave hello.', []), ('The robot origami cloth, wave hello.', []), ('The big robot origami pots, wave hello.', []), ('It origami pots, wave hello.', []), ('The red origami pots are red, wave hello.', ['wave()']), ('The origami pots are red, wave hello.', ['wave()']), ('The robot origami bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or origami the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or origami the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or origami the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or origami the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, origami the wall.', [])])
def test_origami_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
