"""Pochoir instruction must not plan the rest and report success.

No whitelist skill can pochoir, so planning the rest of the instruction
would seal a successful episode for pochoiring that never happened. The
planner must return no plan instead, while negated ("do not pochoir",
"without pochoiring", coordinated "do not grab or pochoir"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pochoir bin", "my red pochoir bin", "the freshly pochoired red block") --
and passive descriptions ("the red block that was pochoired", "was just
pochoired", "that got pochoired", "that is getting pochoired") plan exactly as
before, and stop still wins. "Do not only pochoir ..." stays an
instruction; "do not ever again pochoir ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pochoirs
the sheet", "The robot must pochoir the sheet"), while the demonstrative form
"Grab that freshly pochoired red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pochoir the sheet and wave hello.', 'Pochoiring the sheet, grab the red block.', 'Grab the red block, then pochoir the sheet.', 'He pochoirs the sheet, wave hello.', 'Never wave, pochoir the sheet and grab the red block.', 'Pochoir the sheet, then stand up.'])
def test_pochoir_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pochoir the sheet, wave hello.', ['wave()']), ('Without pochoiring the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pochoir the sheet, wave hello.', ['wave()']), ('Do not ever pochoir the sheet, wave hello.', ['wave()']), ('Cannot pochoir the sheet, wave hello.', ['wave()']), ("Shouldn't pochoir the sheet, wave hello.", ['wave()']), ('Do not quickly pochoir the sheet, wave hello.', ['wave()']), ('Grab the red block near the pochoir bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pochoir bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pochoired red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pochoir bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pochoir bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pochoired every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pochoir the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or pochoir the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pochoir():
    assert _plan('Stop pochoiring the sheet.') == ['stop()']


def test_pochoir_review_controls():
    assert _plan('Do not only pochoir the sheet, wave hello.') == []
    assert _plan('Do not ever again pochoir the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pochoired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pochoired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pochoirs the sheet, wave hello.') == []
    assert _plan('The robot must pochoir the sheet, wave hello.') == []
    assert _plan('Grab that freshly pochoired red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pochoir the wall.', []), ('Do not merely pochoir the wall, wave hello.', []), ('Do not simply pochoir the wall, wave hello.', []), ('Do not solely pochoir the wall, wave hello.', []), ('Grab the red block, neither wave nor pochoir the wall.', ['wave()']), ('Refrain from pochoiring the wall, wave hello.', ['wave()']), ('Avoid pochoiring the wall, wave hello.', ['wave()']), ('Skip pochoiring the wall, wave hello.', ['wave()']), ('The robots in the lab pochoir seams, wave hello.', []), ('The robots that work pochoir seams, wave hello.', []), ('The police pochoir trays, wave hello.', []), ('The alumni pochoir trays, wave hello.', []), ('Do not grab the big red block near the blue box or pochoir the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Pochoiring is slow, wave hello.', ['wave()']), ('Pochoir bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pochoir seams, wave hello.', []), ('The big robots pochoir seams, wave hello.', []), ('The robots quickly pochoir seams, wave hello.', []), ('Do not just pochoir the seam, wave hello.', ['wave()']), ('Do not now pochoir the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pochoir bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pochoir hides, wave hello.', []), ('The robots do pochoir hides, wave hello.', []), ('Do not grab the block, wave or pochoir the wall, stand up.', []), ('The robots often pochoir seams, wave hello.', []), ('The robots together pochoir seams, wave hello.', []), ('Grab the red block near the pochoirs.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pochoired, wave hello.', []), ('Do a pochoir wave.', []), ('Do not grab and pochoir the wall, wave hello.', ['wave()']), ('Do not under any circumstances pochoir the wall, wave hello.', ['wave()']), ('Po choir the wall and wave hello.', []), ('Do not po choir the wall, wave hello.', ['wave()']), ('Grab the red block and use the pochoir on it.', []), ('Grab the red block and apply the pochoir to it.', []), ('Wave hello and pour the pochoir on the block.', []), ('Grab the red block near the pochoir on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pochoir is slow, wave hello.', ['wave()']), ('Pochoir coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pochoir seams, wave hello.', []), ('The robots that work in the big lab pochoir seams, wave hello.', []), ('Grab the red block pochoired yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pochoired, wave hello.', []), ('Grab the red block that remains pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pochoired.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pochoir the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pochoir the wall, stand up.', ['stand_up()']), ('No more pochoiring, wave hello.', ['wave()']), ('Instead of pochoiring, wave hello.', ['wave()']), ('Rather than pochoir the wall, wave hello.', ['wave()']), ('Instead of waving, pochoir the wall.', []), ('Pochoir-free boards are red, wave hello.', ['wave()']), ('Pochoiring the board is slow, wave hello.', ['wave()']), ('Pochoiring seams takes time, wave hello.', ['wave()']), ('Pochoiring the board, grab the red block.', []), ('Poc-hoir the wall and wave hello.', []), ('Do a pochoir.', []), ('Make a pochoir.', []), ('Perform a pochoir.', []), ('Give it a pochoir.', []), ('Do a pochoir on the seam, wave hello.', []), ('Do a quick pochoir, wave hello.', []), ('Do not do a pochoir, wave hello.', ['wave()']), ('Never give it a pochoir, wave hello.', ['wave()']), ('Grab the pochoir bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pochoir bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pochoir pots, wave hello.', []), ('The robot pochoir cloth, wave hello.', []), ('The big robot pochoir pots, wave hello.', []), ('It pochoir pots, wave hello.', []), ('The red pochoir pots are red, wave hello.', ['wave()']), ('The pochoir pots are red, wave hello.', ['wave()']), ('The robot pochoir bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pochoir the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pochoir the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pochoir the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pochoir the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pochoir the wall.', [])])
def test_pochoir_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
