"""Chigirie instruction must not plan the rest and report success.

No whitelist skill can chigirie, so planning the rest of the instruction
would seal a successful episode for chigirieing that never happened. The
planner must return no plan instead, while negated ("do not chigirie",
"without chigirieing", coordinated "do not grab or chigirie"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old chigirie bin", "my red chigirie bin", "the freshly chigirieed red block") --
and passive descriptions ("the red block that was chigirieed", "was just
chigirieed", "that got chigirieed", "that is getting chigirieed") plan exactly as
before, and stop still wins. "Do not only chigirie ..." stays an
instruction; "do not ever again chigirie ..." does not. The noun
exemption never covers a subject verb phrase ("The robot chigiries
the sheet", "The robot must chigirie the sheet"), while the demonstrative form
"Grab that freshly chigirieed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Chigirie the sheet and wave hello.', 'Chigirieing the sheet, grab the red block.', 'Grab the red block, then chigirie the sheet.', 'He chigiries the sheet, wave hello.', 'Never wave, chigirie the sheet and grab the red block.', 'Chigirie the sheet, then stand up.'])
def test_chigirie_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not chigirie the sheet, wave hello.', ['wave()']), ('Without chigirieing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never chigirie the sheet, wave hello.', ['wave()']), ('Do not ever chigirie the sheet, wave hello.', ['wave()']), ('Cannot chigirie the sheet, wave hello.', ['wave()']), ("Shouldn't chigirie the sheet, wave hello.", ['wave()']), ('Do not quickly chigirie the sheet, wave hello.', ['wave()']), ('Grab the red block near the chigirie bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red chigirie bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly chigirieed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old chigirie bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red chigirie bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets chigirieed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or chigirie the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or chigirie the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_chigirie():
    assert _plan('Stop chigirieing the sheet.') == ['stop()']


def test_chigirie_review_controls():
    assert _plan('Do not only chigirie the sheet, wave hello.') == []
    assert _plan('Do not ever again chigirie the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now chigirieed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just chigirieed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot chigiries the sheet, wave hello.') == []
    assert _plan('The robot must chigirie the sheet, wave hello.') == []
    assert _plan('Grab that freshly chigirieed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or chigirie the wall.', []), ('Do not merely chigirie the wall, wave hello.', []), ('Do not simply chigirie the wall, wave hello.', []), ('Do not solely chigirie the wall, wave hello.', []), ('Grab the red block, neither wave nor chigirie the wall.', ['wave()']), ('Refrain from chigirieing the wall, wave hello.', ['wave()']), ('Avoid chigirieing the wall, wave hello.', ['wave()']), ('Skip chigirieing the wall, wave hello.', ['wave()']), ('The robots in the lab chigirie seams, wave hello.', []), ('The robots that work chigirie seams, wave hello.', []), ('The police chigirie trays, wave hello.', []), ('The alumni chigirie trays, wave hello.', []), ('Do not grab the big red block near the blue box or chigirie the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Chigirieing is slow, wave hello.', ['wave()']), ('Chigirie bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots chigirie seams, wave hello.', []), ('The big robots chigirie seams, wave hello.', []), ('The robots quickly chigirie seams, wave hello.', []), ('Do not just chigirie the seam, wave hello.', ['wave()']), ('Do not now chigirie the seam, wave hello.', ['wave()']), ('Grab the red block near the glass chigirie bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children chigirie hides, wave hello.', []), ('The robots do chigirie hides, wave hello.', []), ('Do not grab the block, wave or chigirie the wall, stand up.', []), ('The robots often chigirie seams, wave hello.', []), ('The robots together chigirie seams, wave hello.', []), ('Grab the red block near the chigiries.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining chigirieed, wave hello.', []), ('Do a chigirie wave.', []), ('Do not grab and chigirie the wall, wave hello.', ['wave()']), ('Do not under any circumstances chigirie the wall, wave hello.', ['wave()']), ('Ch igirie the wall and wave hello.', []), ('Do not ch igirie the wall, wave hello.', ['wave()']), ('Grab the red block and use the chigirie on it.', []), ('Grab the red block and apply the chigirie to it.', []), ('Wave hello and pour the chigirie on the block.', []), ('Grab the red block near the chigirie on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Chigirie is slow, wave hello.', ['wave()']), ('Chigirie coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab chigirie seams, wave hello.', []), ('The robots that work in the big lab chigirie seams, wave hello.', []), ('Grab the red block chigirieed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block chigirieed, wave hello.', []), ('Grab the red block that remains chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems chigirieed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or chigirie the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or chigirie the wall, stand up.', ['stand_up()']), ('No more chigirieing, wave hello.', ['wave()']), ('Instead of chigirieing, wave hello.', ['wave()']), ('Rather than chigirie the wall, wave hello.', ['wave()']), ('Instead of waving, chigirie the wall.', []), ('Chigirie-free boards are red, wave hello.', ['wave()']), ('Chigirieing the board is slow, wave hello.', ['wave()']), ('Chigirieing seams takes time, wave hello.', ['wave()']), ('Chigirieing the board, grab the red block.', []), ('Chi-girie the wall and wave hello.', []), ('Do a chigirie.', []), ('Make a chigirie.', []), ('Perform a chigirie.', []), ('Give it a chigirie.', []), ('Do a chigirie on the seam, wave hello.', []), ('Do a quick chigirie, wave hello.', []), ('Do not do a chigirie, wave hello.', ['wave()']), ('Never give it a chigirie, wave hello.', ['wave()']), ('Grab the chigirie bin.', ['walk_toward(target=box)', 'grab()']), ('Make a chigirie bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot chigirie pots, wave hello.', []), ('The robot chigirie cloth, wave hello.', []), ('The big robot chigirie pots, wave hello.', []), ('It chigirie pots, wave hello.', []), ('The red chigirie pots are red, wave hello.', ['wave()']), ('The chigirie pots are red, wave hello.', ['wave()']), ('The robot chigirie bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or chigirie the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or chigirie the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or chigirie the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or chigirie the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, chigirie the wall.', [])])
def test_chigirie_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
