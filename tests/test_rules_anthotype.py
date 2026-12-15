"""Anthotype instruction must not plan the rest and report success.

No whitelist skill can anthotype, so planning the rest of the instruction
would seal a successful episode for anthotyping that never happened. The
planner must return no plan instead, while negated ("do not anthotype",
"without anthotyping", coordinated "do not grab or anthotype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old anthotype bin", "my red anthotype bin", "the freshly anthotyped red block") --
and passive descriptions ("the red block that was anthotyped", "was just
anthotyped", "that got anthotyped", "that is getting anthotyped") plan exactly as
before, and stop still wins. "Do not only anthotype ..." stays an
instruction; "do not ever again anthotype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot anthotypes
the sheet", "The robot must anthotype the sheet"), while the demonstrative form
"Grab that freshly anthotyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Anthotype the sheet and wave hello.', 'Anthotyping the sheet, grab the red block.', 'Grab the red block, then anthotype the sheet.', 'He anthotypes the sheet, wave hello.', 'Never wave, anthotype the sheet and grab the red block.', 'Anthotype the sheet, then stand up.'])
def test_anthotype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not anthotype the sheet, wave hello.', ['wave()']), ('Without anthotyping the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never anthotype the sheet, wave hello.', ['wave()']), ('Do not ever anthotype the sheet, wave hello.', ['wave()']), ('Cannot anthotype the sheet, wave hello.', ['wave()']), ("Shouldn't anthotype the sheet, wave hello.", ['wave()']), ('Do not quickly anthotype the sheet, wave hello.', ['wave()']), ('Grab the red block near the anthotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red anthotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly anthotyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old anthotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red anthotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets anthotyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or anthotype the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or anthotype the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_anthotype():
    assert _plan('Stop anthotyping the sheet.') == ['stop()']


def test_anthotype_review_controls():
    assert _plan('Do not only anthotype the sheet, wave hello.') == []
    assert _plan('Do not ever again anthotype the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now anthotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just anthotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot anthotypes the sheet, wave hello.') == []
    assert _plan('The robot must anthotype the sheet, wave hello.') == []
    assert _plan('Grab that freshly anthotyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or anthotype the wall.', []), ('Do not merely anthotype the wall, wave hello.', []), ('Do not simply anthotype the wall, wave hello.', []), ('Do not solely anthotype the wall, wave hello.', []), ('Grab the red block, neither wave nor anthotype the wall.', ['wave()']), ('Refrain from anthotyping the wall, wave hello.', ['wave()']), ('Avoid anthotyping the wall, wave hello.', ['wave()']), ('Skip anthotyping the wall, wave hello.', ['wave()']), ('The robots in the lab anthotype seams, wave hello.', []), ('The robots that work anthotype seams, wave hello.', []), ('The police anthotype trays, wave hello.', []), ('The alumni anthotype trays, wave hello.', []), ('Do not grab the big red block near the blue box or anthotype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Anthotyping is slow, wave hello.', ['wave()']), ('Anthotype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots anthotype seams, wave hello.', []), ('The big robots anthotype seams, wave hello.', []), ('The robots quickly anthotype seams, wave hello.', []), ('Do not just anthotype the seam, wave hello.', ['wave()']), ('Do not now anthotype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass anthotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children anthotype hides, wave hello.', []), ('The robots do anthotype hides, wave hello.', []), ('Do not grab the block, wave or anthotype the wall, stand up.', []), ('The robots often anthotype seams, wave hello.', []), ('The robots together anthotype seams, wave hello.', []), ('Grab the red block near the anthotypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining anthotyped, wave hello.', []), ('Do a anthotype wave.', []), ('Do not grab and anthotype the wall, wave hello.', ['wave()']), ('Do not under any circumstances anthotype the wall, wave hello.', ['wave()']), ('An thotype the wall and wave hello.', []), ('Do not an thotype the wall, wave hello.', ['wave()']), ('Grab the red block and use the anthotype on it.', []), ('Grab the red block and apply the anthotype to it.', []), ('Wave hello and pour the anthotype on the block.', []), ('Grab the red block near the anthotype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Anthotype is slow, wave hello.', ['wave()']), ('Anthotype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab anthotype seams, wave hello.', []), ('The robots that work in the big lab anthotype seams, wave hello.', []), ('Grab the red block anthotyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block anthotyped, wave hello.', []), ('Grab the red block that remains anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems anthotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or anthotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or anthotype the wall, stand up.', ['stand_up()']), ('No more anthotyping, wave hello.', ['wave()']), ('Instead of anthotyping, wave hello.', ['wave()']), ('Rather than anthotype the wall, wave hello.', ['wave()']), ('Instead of waving, anthotype the wall.', []), ('Anthotype-free boards are red, wave hello.', ['wave()']), ('Anthotyping the board is slow, wave hello.', ['wave()']), ('Anthotyping seams takes time, wave hello.', ['wave()']), ('Anthotyping the board, grab the red block.', []), ('Ant-hotype the wall and wave hello.', [])])
def test_anthotype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
