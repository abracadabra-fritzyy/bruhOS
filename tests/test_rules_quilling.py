"""Quilling instruction must not plan the rest and report success.

No whitelist skill can quilling, so planning the rest of the instruction
would seal a successful episode for quillinging that never happened. The
planner must return no plan instead, while negated ("do not quilling",
"without quillinging", coordinated "do not grab or quilling"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old quilling bin", "my red quilling bin", "the freshly quillinged red block") --
and passive descriptions ("the red block that was quillinged", "was just
quillinged", "that got quillinged", "that is getting quillinged") plan exactly as
before, and stop still wins. "Do not only quilling ..." stays an
instruction; "do not ever again quilling ..." does not. The noun
exemption never covers a subject verb phrase ("The robot quillings
the sheet", "The robot must quilling the sheet"), while the demonstrative form
"Grab that freshly quillinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Quilling the sheet and wave hello.', 'Quillinging the sheet, grab the red block.', 'Grab the red block, then quilling the sheet.', 'He quillings the sheet, wave hello.', 'Never wave, quilling the sheet and grab the red block.', 'Quilling the sheet, then stand up.'])
def test_quilling_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not quilling the sheet, wave hello.', ['wave()']), ('Without quillinging the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never quilling the sheet, wave hello.', ['wave()']), ('Do not ever quilling the sheet, wave hello.', ['wave()']), ('Cannot quilling the sheet, wave hello.', ['wave()']), ("Shouldn't quilling the sheet, wave hello.", ['wave()']), ('Do not quickly quilling the sheet, wave hello.', ['wave()']), ('Grab the red block near the quilling bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red quilling bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly quillinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old quilling bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red quilling bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets quillinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or quilling the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or quilling the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_quilling():
    assert _plan('Stop quillinging the sheet.') == ['stop()']


def test_quilling_review_controls():
    assert _plan('Do not only quilling the sheet, wave hello.') == []
    assert _plan('Do not ever again quilling the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now quillinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just quillinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot quillings the sheet, wave hello.') == []
    assert _plan('The robot must quilling the sheet, wave hello.') == []
    assert _plan('Grab that freshly quillinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or quilling the wall.', []), ('Do not merely quilling the wall, wave hello.', []), ('Do not simply quilling the wall, wave hello.', []), ('Do not solely quilling the wall, wave hello.', []), ('Grab the red block, neither wave nor quilling the wall.', ['wave()']), ('Refrain from quillinging the wall, wave hello.', ['wave()']), ('Avoid quillinging the wall, wave hello.', ['wave()']), ('Skip quillinging the wall, wave hello.', ['wave()']), ('The robots in the lab quilling seams, wave hello.', []), ('The robots that work quilling seams, wave hello.', []), ('The police quilling trays, wave hello.', []), ('The alumni quilling trays, wave hello.', []), ('Do not grab the big red block near the blue box or quilling the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Quillinging is slow, wave hello.', ['wave()']), ('Quilling bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots quilling seams, wave hello.', []), ('The big robots quilling seams, wave hello.', []), ('The robots quickly quilling seams, wave hello.', []), ('Do not just quilling the seam, wave hello.', ['wave()']), ('Do not now quilling the seam, wave hello.', ['wave()']), ('Grab the red block near the glass quilling bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children quilling hides, wave hello.', []), ('The robots do quilling hides, wave hello.', []), ('Do not grab the block, wave or quilling the wall, stand up.', []), ('The robots often quilling seams, wave hello.', []), ('The robots together quilling seams, wave hello.', []), ('Grab the red block near the quillings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining quillinged, wave hello.', []), ('Do a quilling wave.', []), ('Do not grab and quilling the wall, wave hello.', ['wave()']), ('Do not under any circumstances quilling the wall, wave hello.', ['wave()']), ('Qu illing the wall and wave hello.', []), ('Do not qu illing the wall, wave hello.', ['wave()']), ('Grab the red block and use the quilling on it.', []), ('Grab the red block and apply the quilling to it.', []), ('Wave hello and pour the quilling on the block.', []), ('Grab the red block near the quilling on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Quilling is slow, wave hello.', ['wave()']), ('Quilling coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab quilling seams, wave hello.', []), ('The robots that work in the big lab quilling seams, wave hello.', []), ('Grab the red block quillinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block quillinged, wave hello.', []), ('Grab the red block that remains quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems quillinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or quilling the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or quilling the wall, stand up.', ['stand_up()']), ('No more quillinging, wave hello.', ['wave()']), ('Instead of quillinging, wave hello.', ['wave()']), ('Rather than quilling the wall, wave hello.', ['wave()']), ('Instead of waving, quilling the wall.', []), ('Quilling-free boards are red, wave hello.', ['wave()']), ('Quillinging the board is slow, wave hello.', ['wave()']), ('Quillinging seams takes time, wave hello.', ['wave()']), ('Quillinging the board, grab the red block.', []), ('Qui-lling the wall and wave hello.', []), ('Do a quilling.', []), ('Make a quilling.', []), ('Perform a quilling.', []), ('Give it a quilling.', []), ('Do a quilling on the seam, wave hello.', []), ('Do a quick quilling, wave hello.', []), ('Do not do a quilling, wave hello.', ['wave()']), ('Never give it a quilling, wave hello.', ['wave()']), ('Grab the quilling bin.', ['walk_toward(target=box)', 'grab()']), ('Make a quilling bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot quilling pots, wave hello.', []), ('The robot quilling cloth, wave hello.', []), ('The big robot quilling pots, wave hello.', []), ('It quilling pots, wave hello.', []), ('The red quilling pots are red, wave hello.', ['wave()']), ('The quilling pots are red, wave hello.', ['wave()']), ('The robot quilling bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or quilling the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or quilling the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or quilling the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or quilling the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, quilling the wall.', [])])
def test_quilling_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
