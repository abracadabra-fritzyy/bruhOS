"""Ziatype instruction must not plan the rest and report success.

No whitelist skill can ziatype, so planning the rest of the instruction
would seal a successful episode for ziatyping that never happened. The
planner must return no plan instead, while negated ("do not ziatype",
"without ziatyping", coordinated "do not grab or ziatype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ziatype bin", "my red ziatype bin", "the freshly ziatyped red block") --
and passive descriptions ("the red block that was ziatyped", "was just
ziatyped", "that got ziatyped", "that is getting ziatyped") plan exactly as
before, and stop still wins. "Do not only ziatype ..." stays an
instruction; "do not ever again ziatype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ziatypes
the sheet", "The robot must ziatype the sheet"), while the demonstrative form
"Grab that freshly ziatyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ziatype the sheet and wave hello.', 'Ziatyping the sheet, grab the red block.', 'Grab the red block, then ziatype the sheet.', 'He ziatypes the sheet, wave hello.', 'Never wave, ziatype the sheet and grab the red block.', 'Ziatype the sheet, then stand up.'])
def test_ziatype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ziatype the sheet, wave hello.', ['wave()']), ('Without ziatyping the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ziatype the sheet, wave hello.', ['wave()']), ('Do not ever ziatype the sheet, wave hello.', ['wave()']), ('Cannot ziatype the sheet, wave hello.', ['wave()']), ("Shouldn't ziatype the sheet, wave hello.", ['wave()']), ('Do not quickly ziatype the sheet, wave hello.', ['wave()']), ('Grab the red block near the ziatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ziatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ziatyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ziatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ziatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ziatyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ziatype the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or ziatype the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ziatype():
    assert _plan('Stop ziatyping the sheet.') == ['stop()']


def test_ziatype_review_controls():
    assert _plan('Do not only ziatype the sheet, wave hello.') == []
    assert _plan('Do not ever again ziatype the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ziatyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ziatyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ziatypes the sheet, wave hello.') == []
    assert _plan('The robot must ziatype the sheet, wave hello.') == []
    assert _plan('Grab that freshly ziatyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ziatype the wall.', []), ('Do not merely ziatype the wall, wave hello.', []), ('Do not simply ziatype the wall, wave hello.', []), ('Do not solely ziatype the wall, wave hello.', []), ('Grab the red block, neither wave nor ziatype the wall.', ['wave()']), ('Refrain from ziatyping the wall, wave hello.', ['wave()']), ('Avoid ziatyping the wall, wave hello.', ['wave()']), ('Skip ziatyping the wall, wave hello.', ['wave()']), ('The robots in the lab ziatype seams, wave hello.', []), ('The robots that work ziatype seams, wave hello.', []), ('The police ziatype trays, wave hello.', []), ('The alumni ziatype trays, wave hello.', []), ('Do not grab the big red block near the blue box or ziatype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Ziatyping is slow, wave hello.', ['wave()']), ('Ziatype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ziatype seams, wave hello.', []), ('The big robots ziatype seams, wave hello.', []), ('The robots quickly ziatype seams, wave hello.', []), ('Do not just ziatype the seam, wave hello.', ['wave()']), ('Do not now ziatype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ziatype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ziatype hides, wave hello.', []), ('The robots do ziatype hides, wave hello.', []), ('Do not grab the block, wave or ziatype the wall, stand up.', []), ('The robots often ziatype seams, wave hello.', []), ('The robots together ziatype seams, wave hello.', []), ('Grab the red block near the ziatypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ziatyped, wave hello.', []), ('Do a ziatype wave.', []), ('Do not grab and ziatype the wall, wave hello.', ['wave()']), ('Do not under any circumstances ziatype the wall, wave hello.', ['wave()']), ('Zi atype the wall and wave hello.', []), ('Do not zi atype the wall, wave hello.', ['wave()']), ('Grab the red block and use the ziatype on it.', []), ('Grab the red block and apply the ziatype to it.', []), ('Wave hello and pour the ziatype on the block.', []), ('Grab the red block near the ziatype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ziatype is slow, wave hello.', ['wave()']), ('Ziatype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ziatype seams, wave hello.', []), ('The robots that work in the big lab ziatype seams, wave hello.', []), ('Grab the red block ziatyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ziatyped, wave hello.', []), ('Grab the red block that remains ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ziatyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ziatype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ziatype the wall, stand up.', ['stand_up()']), ('No more ziatyping, wave hello.', ['wave()']), ('Instead of ziatyping, wave hello.', ['wave()']), ('Rather than ziatype the wall, wave hello.', ['wave()']), ('Instead of waving, ziatype the wall.', []), ('Ziatype-free boards are red, wave hello.', ['wave()']), ('Ziatyping the board is slow, wave hello.', ['wave()']), ('Ziatyping seams takes time, wave hello.', ['wave()']), ('Ziatyping the board, grab the red block.', []), ('Zia-type the wall and wave hello.', []), ('Do a ziatype.', []), ('Make a ziatype.', []), ('Perform a ziatype.', []), ('Give it a ziatype.', []), ('Do a ziatype on the seam, wave hello.', []), ('Do a quick ziatype, wave hello.', []), ('Do not do a ziatype, wave hello.', ['wave()']), ('Never give it a ziatype, wave hello.', ['wave()']), ('Grab the ziatype bin.', ['walk_toward(target=box)', 'grab()']), ('Make a ziatype bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot ziatype pots, wave hello.', []), ('The robot ziatype cloth, wave hello.', []), ('The big robot ziatype pots, wave hello.', []), ('It ziatype pots, wave hello.', []), ('The red ziatype pots are red, wave hello.', ['wave()']), ('The ziatype pots are red, wave hello.', ['wave()']), ('The robot ziatype bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or ziatype the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or ziatype the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or ziatype the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or ziatype the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, ziatype the wall.', [])])
def test_ziatype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
