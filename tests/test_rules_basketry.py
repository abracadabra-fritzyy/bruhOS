"""Basketry instruction must not plan the rest and report success.

No whitelist skill can basketry, so planning the rest of the instruction
would seal a successful episode for basketrying that never happened. The
planner must return no plan instead, while negated ("do not basketry",
"without basketrying", coordinated "do not grab or basketry"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old basketry bin", "my red basketry bin", "the freshly basketryed red block") --
and passive descriptions ("the red block that was basketryed", "was just
basketryed", "that got basketryed", "that is getting basketryed") plan exactly as
before, and stop still wins. "Do not only basketry ..." stays an
instruction; "do not ever again basketry ..." does not. The noun
exemption never covers a subject verb phrase ("The robot basketrys
the tray", "The robot must basketry the tray"), while the demonstrative form
"Grab that freshly basketryed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Basketry the tray and wave hello.', 'Basketrying the tray, grab the red block.', 'Grab the red block, then basketry the tray.', 'He basketrys the tray, wave hello.', 'Never wave, basketry the tray and grab the red block.', 'Basketry the tray, then stand up.'])
def test_basketry_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not basketry the tray, wave hello.', ['wave()']), ('Without basketrying the tray, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never basketry the tray, wave hello.', ['wave()']), ('Do not ever basketry the tray, wave hello.', ['wave()']), ('Cannot basketry the tray, wave hello.', ['wave()']), ("Shouldn't basketry the tray, wave hello.", ['wave()']), ('Do not quickly basketry the tray, wave hello.', ['wave()']), ('Grab the red block near the basketry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red basketry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly basketryed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old basketry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red basketry bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets basketryed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or basketry the tray, stand up.', ['stand_up()']), ('Do not grab the big red block or basketry the tray, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_basketry():
    assert _plan('Stop basketrying the tray.') == ['stop()']


def test_basketry_review_controls():
    assert _plan('Do not only basketry the tray, wave hello.') == []
    assert _plan('Do not ever again basketry the tray, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now basketryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just basketryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot basketrys the tray, wave hello.') == []
    assert _plan('The robot must basketry the tray, wave hello.') == []
    assert _plan('Grab that freshly basketryed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or basketry the wall.', []), ('Do not merely basketry the wall, wave hello.', []), ('Do not simply basketry the wall, wave hello.', []), ('Do not solely basketry the wall, wave hello.', []), ('Grab the red block, neither wave nor basketry the wall.', ['wave()']), ('Refrain from basketrying the wall, wave hello.', ['wave()']), ('Avoid basketrying the wall, wave hello.', ['wave()']), ('Skip basketrying the wall, wave hello.', ['wave()']), ('The robots in the lab basketry seams, wave hello.', []), ('The robots that work basketry seams, wave hello.', []), ('The police basketry trays, wave hello.', []), ('The alumni basketry trays, wave hello.', []), ('Do not grab the big red block near the blue box or basketry the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Basketrying is slow, wave hello.', ['wave()']), ('Basketry bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots basketry seams, wave hello.', []), ('The big robots basketry seams, wave hello.', []), ('The robots quickly basketry seams, wave hello.', []), ('Do not just basketry the seam, wave hello.', ['wave()']), ('Do not now basketry the seam, wave hello.', ['wave()']), ('Grab the red block near the glass basketry bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children basketry hides, wave hello.', []), ('The robots do basketry hides, wave hello.', []), ('Do not grab the block, wave or basketry the wall, stand up.', []), ('The robots often basketry seams, wave hello.', []), ('The robots together basketry seams, wave hello.', []), ('Grab the red block near the basketrys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining basketryed, wave hello.', []), ('Do a basketry wave.', []), ('Do not grab and basketry the wall, wave hello.', ['wave()']), ('Do not under any circumstances basketry the wall, wave hello.', ['wave()']), ('Ba sketry the wall and wave hello.', []), ('Do not ba sketry the wall, wave hello.', ['wave()']), ('Grab the red block and use the basketry on it.', []), ('Grab the red block and apply the basketry to it.', []), ('Wave hello and pour the basketry on the block.', []), ('Grab the red block near the basketry on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Basketry is slow, wave hello.', ['wave()']), ('Basketry coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab basketry seams, wave hello.', []), ('The robots that work in the big lab basketry seams, wave hello.', []), ('Grab the red block basketryed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block basketryed, wave hello.', []), ('Grab the red block that remains basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems basketryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or basketry the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or basketry the wall, stand up.', ['stand_up()']), ('No more basketrying, wave hello.', ['wave()']), ('Instead of basketrying, wave hello.', ['wave()']), ('Rather than basketry the wall, wave hello.', ['wave()']), ('Instead of waving, basketry the wall.', []), ('Basketry-free boards are red, wave hello.', ['wave()']), ('Basketrying the board is slow, wave hello.', ['wave()']), ('Basketrying seams takes time, wave hello.', ['wave()']), ('Basketrying the board, grab the red block.', []), ('Bas-ketry the wall and wave hello.', []), ('Do a basketry.', []), ('Make a basketry.', []), ('Perform a basketry.', []), ('Give it a basketry.', []), ('Do a basketry on the seam, wave hello.', []), ('Do a quick basketry, wave hello.', []), ('Do not do a basketry, wave hello.', ['wave()']), ('Never give it a basketry, wave hello.', ['wave()']), ('Grab the basketry bin.', ['walk_toward(target=box)', 'grab()']), ('Make a basketry bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot basketry pots, wave hello.', []), ('The robot basketry cloth, wave hello.', []), ('The big robot basketry pots, wave hello.', []), ('It basketry pots, wave hello.', []), ('The red basketry pots are red, wave hello.', ['wave()']), ('The basketry pots are red, wave hello.', ['wave()']), ('The robot basketry bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or basketry the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or basketry the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or basketry the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or basketry the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, basketry the wall.', [])])
def test_basketry_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
