"""Argyrotype instruction must not plan the rest and report success.

No whitelist skill can argyrotype, so planning the rest of the instruction
would seal a successful episode for argyrotyping that never happened. The
planner must return no plan instead, while negated ("do not argyrotype",
"without argyrotyping", coordinated "do not grab or argyrotype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old argyrotype bin", "my red argyrotype bin", "the freshly argyrotyped red block") --
and passive descriptions ("the red block that was argyrotyped", "was just
argyrotyped", "that got argyrotyped", "that is getting argyrotyped") plan exactly as
before, and stop still wins. "Do not only argyrotype ..." stays an
instruction; "do not ever again argyrotype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot argyrotypes
the sheet", "The robot must argyrotype the sheet"), while the demonstrative form
"Grab that freshly argyrotyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Argyrotype the sheet and wave hello.', 'Argyrotyping the sheet, grab the red block.', 'Grab the red block, then argyrotype the sheet.', 'He argyrotypes the sheet, wave hello.', 'Never wave, argyrotype the sheet and grab the red block.', 'Argyrotype the sheet, then stand up.'])
def test_argyrotype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not argyrotype the sheet, wave hello.', ['wave()']), ('Without argyrotyping the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never argyrotype the sheet, wave hello.', ['wave()']), ('Do not ever argyrotype the sheet, wave hello.', ['wave()']), ('Cannot argyrotype the sheet, wave hello.', ['wave()']), ("Shouldn't argyrotype the sheet, wave hello.", ['wave()']), ('Do not quickly argyrotype the sheet, wave hello.', ['wave()']), ('Grab the red block near the argyrotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red argyrotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly argyrotyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old argyrotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red argyrotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets argyrotyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or argyrotype the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or argyrotype the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_argyrotype():
    assert _plan('Stop argyrotyping the sheet.') == ['stop()']


def test_argyrotype_review_controls():
    assert _plan('Do not only argyrotype the sheet, wave hello.') == []
    assert _plan('Do not ever again argyrotype the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now argyrotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just argyrotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot argyrotypes the sheet, wave hello.') == []
    assert _plan('The robot must argyrotype the sheet, wave hello.') == []
    assert _plan('Grab that freshly argyrotyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or argyrotype the wall.', []), ('Do not merely argyrotype the wall, wave hello.', []), ('Do not simply argyrotype the wall, wave hello.', []), ('Do not solely argyrotype the wall, wave hello.', []), ('Grab the red block, neither wave nor argyrotype the wall.', ['wave()']), ('Refrain from argyrotyping the wall, wave hello.', ['wave()']), ('Avoid argyrotyping the wall, wave hello.', ['wave()']), ('Skip argyrotyping the wall, wave hello.', ['wave()']), ('The robots in the lab argyrotype seams, wave hello.', []), ('The robots that work argyrotype seams, wave hello.', []), ('The police argyrotype trays, wave hello.', []), ('The alumni argyrotype trays, wave hello.', []), ('Do not grab the big red block near the blue box or argyrotype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Argyrotyping is slow, wave hello.', ['wave()']), ('Argyrotype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots argyrotype seams, wave hello.', []), ('The big robots argyrotype seams, wave hello.', []), ('The robots quickly argyrotype seams, wave hello.', []), ('Do not just argyrotype the seam, wave hello.', ['wave()']), ('Do not now argyrotype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass argyrotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children argyrotype hides, wave hello.', []), ('The robots do argyrotype hides, wave hello.', []), ('Do not grab the block, wave or argyrotype the wall, stand up.', []), ('The robots often argyrotype seams, wave hello.', []), ('The robots together argyrotype seams, wave hello.', []), ('Grab the red block near the argyrotypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining argyrotyped, wave hello.', []), ('Do a argyrotype wave.', []), ('Do not grab and argyrotype the wall, wave hello.', ['wave()']), ('Do not under any circumstances argyrotype the wall, wave hello.', ['wave()']), ('Ar gyrotype the wall and wave hello.', []), ('Do not ar gyrotype the wall, wave hello.', ['wave()']), ('Grab the red block and use the argyrotype on it.', []), ('Grab the red block and apply the argyrotype to it.', []), ('Wave hello and pour the argyrotype on the block.', []), ('Grab the red block near the argyrotype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Argyrotype is slow, wave hello.', ['wave()']), ('Argyrotype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab argyrotype seams, wave hello.', []), ('The robots that work in the big lab argyrotype seams, wave hello.', []), ('Grab the red block argyrotyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block argyrotyped, wave hello.', []), ('Grab the red block that remains argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems argyrotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or argyrotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or argyrotype the wall, stand up.', ['stand_up()']), ('No more argyrotyping, wave hello.', ['wave()']), ('Instead of argyrotyping, wave hello.', ['wave()']), ('Rather than argyrotype the wall, wave hello.', ['wave()']), ('Instead of waving, argyrotype the wall.', []), ('Argyrotype-free boards are red, wave hello.', ['wave()']), ('Argyrotyping the board is slow, wave hello.', ['wave()']), ('Argyrotyping seams takes time, wave hello.', ['wave()']), ('Argyrotyping the board, grab the red block.', []), ('Arg-yrotype the wall and wave hello.', []), ('Do a argyrotype.', []), ('Make a argyrotype.', []), ('Perform a argyrotype.', []), ('Give it a argyrotype.', []), ('Do a argyrotype on the seam, wave hello.', []), ('Do a quick argyrotype, wave hello.', []), ('Do not do a argyrotype, wave hello.', ['wave()']), ('Never give it a argyrotype, wave hello.', ['wave()']), ('Grab the argyrotype bin.', ['walk_toward(target=box)', 'grab()']), ('Make a argyrotype bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot argyrotype pots, wave hello.', []), ('The robot argyrotype cloth, wave hello.', []), ('The big robot argyrotype pots, wave hello.', []), ('It argyrotype pots, wave hello.', []), ('The red argyrotype pots are red, wave hello.', ['wave()']), ('The argyrotype pots are red, wave hello.', ['wave()']), ('The robot argyrotype bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or argyrotype the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or argyrotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or argyrotype the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or argyrotype the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, argyrotype the wall.', [])])
def test_argyrotype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
