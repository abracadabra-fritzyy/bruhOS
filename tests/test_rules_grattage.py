"""Grattage instruction must not plan the rest and report success.

No whitelist skill can grattage, so planning the rest of the instruction
would seal a successful episode for grattageing that never happened. The
planner must return no plan instead, while negated ("do not grattage",
"without grattageing", coordinated "do not grab or grattage"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old grattage bin", "my red grattage bin", "the freshly grattageed red block") --
and passive descriptions ("the red block that was grattageed", "was just
grattageed", "that got grattageed", "that is getting grattageed") plan exactly as
before, and stop still wins. "Do not only grattage ..." stays an
instruction; "do not ever again grattage ..." does not. The noun
exemption never covers a subject verb phrase ("The robot grattages
the sheet", "The robot must grattage the sheet"), while the demonstrative form
"Grab that freshly grattageed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Grattage the sheet and wave hello.', 'Grattageing the sheet, grab the red block.', 'Grab the red block, then grattage the sheet.', 'He grattages the sheet, wave hello.', 'Never wave, grattage the sheet and grab the red block.', 'Grattage the sheet, then stand up.'])
def test_grattage_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grattage the sheet, wave hello.', ['wave()']), ('Without grattageing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never grattage the sheet, wave hello.', ['wave()']), ('Do not ever grattage the sheet, wave hello.', ['wave()']), ('Cannot grattage the sheet, wave hello.', ['wave()']), ("Shouldn't grattage the sheet, wave hello.", ['wave()']), ('Do not quickly grattage the sheet, wave hello.', ['wave()']), ('Grab the red block near the grattage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red grattage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly grattageed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old grattage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red grattage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets grattageed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or grattage the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or grattage the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_grattage():
    assert _plan('Stop grattageing the sheet.') == ['stop()']


def test_grattage_review_controls():
    assert _plan('Do not only grattage the sheet, wave hello.') == []
    assert _plan('Do not ever again grattage the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now grattageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just grattageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot grattages the sheet, wave hello.') == []
    assert _plan('The robot must grattage the sheet, wave hello.') == []
    assert _plan('Grab that freshly grattageed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or grattage the wall.', []), ('Do not merely grattage the wall, wave hello.', []), ('Do not simply grattage the wall, wave hello.', []), ('Do not solely grattage the wall, wave hello.', []), ('Grab the red block, neither wave nor grattage the wall.', ['wave()']), ('Refrain from grattageing the wall, wave hello.', ['wave()']), ('Avoid grattageing the wall, wave hello.', ['wave()']), ('Skip grattageing the wall, wave hello.', ['wave()']), ('The robots in the lab grattage seams, wave hello.', []), ('The robots that work grattage seams, wave hello.', []), ('The police grattage trays, wave hello.', []), ('The alumni grattage trays, wave hello.', []), ('Do not grab the big red block near the blue box or grattage the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grattageing is slow, wave hello.', ['wave()']), ('Grattage bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots grattage seams, wave hello.', []), ('The big robots grattage seams, wave hello.', []), ('The robots quickly grattage seams, wave hello.', []), ('Do not just grattage the seam, wave hello.', ['wave()']), ('Do not now grattage the seam, wave hello.', ['wave()']), ('Grab the red block near the glass grattage bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children grattage hides, wave hello.', []), ('The robots do grattage hides, wave hello.', []), ('Do not grab the block, wave or grattage the wall, stand up.', []), ('The robots often grattage seams, wave hello.', []), ('The robots together grattage seams, wave hello.', []), ('Grab the red block near the grattages.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining grattageed, wave hello.', []), ('Do a grattage wave.', []), ('Do not grab and grattage the wall, wave hello.', ['wave()']), ('Do not under any circumstances grattage the wall, wave hello.', ['wave()']), ('Gr attage the wall and wave hello.', []), ('Do not gr attage the wall, wave hello.', ['wave()']), ('Grab the red block and use the grattage on it.', []), ('Grab the red block and apply the grattage to it.', []), ('Wave hello and pour the grattage on the block.', []), ('Grab the red block near the grattage on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Grattage is slow, wave hello.', ['wave()']), ('Grattage coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab grattage seams, wave hello.', []), ('The robots that work in the big lab grattage seams, wave hello.', []), ('Grab the red block grattageed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block grattageed, wave hello.', []), ('Grab the red block that remains grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems grattageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or grattage the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or grattage the wall, stand up.', ['stand_up()']), ('No more grattageing, wave hello.', ['wave()']), ('Instead of grattageing, wave hello.', ['wave()']), ('Rather than grattage the wall, wave hello.', ['wave()']), ('Instead of waving, grattage the wall.', []), ('Grattage-free boards are red, wave hello.', ['wave()']), ('Grattageing the board is slow, wave hello.', ['wave()']), ('Grattageing seams takes time, wave hello.', ['wave()']), ('Grattageing the board, grab the red block.', []), ('Gra-ttage the wall and wave hello.', []), ('Do a grattage.', []), ('Make a grattage.', []), ('Perform a grattage.', []), ('Give it a grattage.', []), ('Do a grattage on the seam, wave hello.', []), ('Do a quick grattage, wave hello.', []), ('Do not do a grattage, wave hello.', ['wave()']), ('Never give it a grattage, wave hello.', ['wave()']), ('Grab the grattage bin.', ['walk_toward(target=box)', 'grab()']), ('Make a grattage bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot grattage pots, wave hello.', []), ('The robot grattage cloth, wave hello.', []), ('The big robot grattage pots, wave hello.', []), ('It grattage pots, wave hello.', []), ('The red grattage pots are red, wave hello.', ['wave()']), ('The grattage pots are red, wave hello.', ['wave()']), ('The robot grattage bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or grattage the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or grattage the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or grattage the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or grattage the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, grattage the wall.', [])])
def test_grattage_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
