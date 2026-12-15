"""Chrysotype instruction must not plan the rest and report success.

No whitelist skill can chrysotype, so planning the rest of the instruction
would seal a successful episode for chrysotyping that never happened. The
planner must return no plan instead, while negated ("do not chrysotype",
"without chrysotyping", coordinated "do not grab or chrysotype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old chrysotype bin", "my red chrysotype bin", "the freshly chrysotyped red block") --
and passive descriptions ("the red block that was chrysotyped", "was just
chrysotyped", "that got chrysotyped", "that is getting chrysotyped") plan exactly as
before, and stop still wins. "Do not only chrysotype ..." stays an
instruction; "do not ever again chrysotype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot chrysotypes
the sheet", "The robot must chrysotype the sheet"), while the demonstrative form
"Grab that freshly chrysotyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Chrysotype the sheet and wave hello.', 'Chrysotyping the sheet, grab the red block.', 'Grab the red block, then chrysotype the sheet.', 'He chrysotypes the sheet, wave hello.', 'Never wave, chrysotype the sheet and grab the red block.', 'Chrysotype the sheet, then stand up.'])
def test_chrysotype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not chrysotype the sheet, wave hello.', ['wave()']), ('Without chrysotyping the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never chrysotype the sheet, wave hello.', ['wave()']), ('Do not ever chrysotype the sheet, wave hello.', ['wave()']), ('Cannot chrysotype the sheet, wave hello.', ['wave()']), ("Shouldn't chrysotype the sheet, wave hello.", ['wave()']), ('Do not quickly chrysotype the sheet, wave hello.', ['wave()']), ('Grab the red block near the chrysotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red chrysotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly chrysotyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old chrysotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red chrysotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets chrysotyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or chrysotype the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or chrysotype the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_chrysotype():
    assert _plan('Stop chrysotyping the sheet.') == ['stop()']


def test_chrysotype_review_controls():
    assert _plan('Do not only chrysotype the sheet, wave hello.') == []
    assert _plan('Do not ever again chrysotype the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now chrysotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just chrysotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot chrysotypes the sheet, wave hello.') == []
    assert _plan('The robot must chrysotype the sheet, wave hello.') == []
    assert _plan('Grab that freshly chrysotyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or chrysotype the wall.', []), ('Do not merely chrysotype the wall, wave hello.', []), ('Do not simply chrysotype the wall, wave hello.', []), ('Do not solely chrysotype the wall, wave hello.', []), ('Grab the red block, neither wave nor chrysotype the wall.', ['wave()']), ('Refrain from chrysotyping the wall, wave hello.', ['wave()']), ('Avoid chrysotyping the wall, wave hello.', ['wave()']), ('Skip chrysotyping the wall, wave hello.', ['wave()']), ('The robots in the lab chrysotype seams, wave hello.', []), ('The robots that work chrysotype seams, wave hello.', []), ('The police chrysotype trays, wave hello.', []), ('The alumni chrysotype trays, wave hello.', []), ('Do not grab the big red block near the blue box or chrysotype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Chrysotyping is slow, wave hello.', ['wave()']), ('Chrysotype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots chrysotype seams, wave hello.', []), ('The big robots chrysotype seams, wave hello.', []), ('The robots quickly chrysotype seams, wave hello.', []), ('Do not just chrysotype the seam, wave hello.', ['wave()']), ('Do not now chrysotype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass chrysotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children chrysotype hides, wave hello.', []), ('The robots do chrysotype hides, wave hello.', []), ('Do not grab the block, wave or chrysotype the wall, stand up.', []), ('The robots often chrysotype seams, wave hello.', []), ('The robots together chrysotype seams, wave hello.', []), ('Grab the red block near the chrysotypes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining chrysotyped, wave hello.', []), ('Do a chrysotype wave.', []), ('Do not grab and chrysotype the wall, wave hello.', ['wave()']), ('Do not under any circumstances chrysotype the wall, wave hello.', ['wave()']), ('Ch rysotype the wall and wave hello.', []), ('Do not ch rysotype the wall, wave hello.', ['wave()']), ('Grab the red block and use the chrysotype on it.', []), ('Grab the red block and apply the chrysotype to it.', []), ('Wave hello and pour the chrysotype on the block.', []), ('Grab the red block near the chrysotype on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Chrysotype is slow, wave hello.', ['wave()']), ('Chrysotype coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab chrysotype seams, wave hello.', []), ('The robots that work in the big lab chrysotype seams, wave hello.', []), ('Grab the red block chrysotyped yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block chrysotyped, wave hello.', []), ('Grab the red block that remains chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems chrysotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or chrysotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or chrysotype the wall, stand up.', ['stand_up()']), ('No more chrysotyping, wave hello.', ['wave()']), ('Instead of chrysotyping, wave hello.', ['wave()']), ('Rather than chrysotype the wall, wave hello.', ['wave()']), ('Instead of waving, chrysotype the wall.', []), ('Chrysotype-free boards are red, wave hello.', ['wave()']), ('Chrysotyping the board is slow, wave hello.', ['wave()']), ('Chrysotyping seams takes time, wave hello.', ['wave()']), ('Chrysotyping the board, grab the red block.', []), ('Chr-ysotype the wall and wave hello.', []), ('Do a chrysotype.', []), ('Make a chrysotype.', []), ('Perform a chrysotype.', []), ('Give it a chrysotype.', []), ('Do a chrysotype on the seam, wave hello.', []), ('Do a quick chrysotype, wave hello.', []), ('Do not do a chrysotype, wave hello.', ['wave()']), ('Never give it a chrysotype, wave hello.', ['wave()']), ('Grab the chrysotype bin.', ['walk_toward(target=box)', 'grab()']), ('Make a chrysotype bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot chrysotype pots, wave hello.', []), ('The robot chrysotype cloth, wave hello.', []), ('The big robot chrysotype pots, wave hello.', []), ('It chrysotype pots, wave hello.', []), ('The red chrysotype pots are red, wave hello.', ['wave()']), ('The chrysotype pots are red, wave hello.', ['wave()']), ('The robot chrysotype bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or chrysotype the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or chrysotype the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or chrysotype the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or chrysotype the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, chrysotype the wall.', [])])
def test_chrysotype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
