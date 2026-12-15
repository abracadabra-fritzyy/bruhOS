"""Chemigram instruction must not plan the rest and report success.

No whitelist skill can chemigram, so planning the rest of the instruction
would seal a successful episode for chemigramming that never happened. The
planner must return no plan instead, while negated ("do not chemigram",
"without chemigramming", coordinated "do not grab or chemigram"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old chemigram bin", "my red chemigram bin", "the freshly chemigrammed red block") --
and passive descriptions ("the red block that was chemigrammed", "was just
chemigrammed", "that got chemigrammed", "that is getting chemigrammed") plan exactly as
before, and stop still wins. "Do not only chemigram ..." stays an
instruction; "do not ever again chemigram ..." does not. The noun
exemption never covers a subject verb phrase ("The robot chemigrams
the sheet", "The robot must chemigram the sheet"), while the demonstrative form
"Grab that freshly chemigrammed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Chemigram the sheet and wave hello.', 'Chemigramming the sheet, grab the red block.', 'Grab the red block, then chemigram the sheet.', 'He chemigrams the sheet, wave hello.', 'Never wave, chemigram the sheet and grab the red block.', 'Chemigram the sheet, then stand up.'])
def test_chemigram_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not chemigram the sheet, wave hello.', ['wave()']), ('Without chemigramming the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never chemigram the sheet, wave hello.', ['wave()']), ('Do not ever chemigram the sheet, wave hello.', ['wave()']), ('Cannot chemigram the sheet, wave hello.', ['wave()']), ("Shouldn't chemigram the sheet, wave hello.", ['wave()']), ('Do not quickly chemigram the sheet, wave hello.', ['wave()']), ('Grab the red block near the chemigram bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red chemigram bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly chemigrammed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old chemigram bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red chemigram bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets chemigrammed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or chemigram the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or chemigram the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_chemigram():
    assert _plan('Stop chemigramming the sheet.') == ['stop()']


def test_chemigram_review_controls():
    assert _plan('Do not only chemigram the sheet, wave hello.') == []
    assert _plan('Do not ever again chemigram the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now chemigrammed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just chemigrammed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot chemigrams the sheet, wave hello.') == []
    assert _plan('The robot must chemigram the sheet, wave hello.') == []
    assert _plan('Grab that freshly chemigrammed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or chemigram the wall.', []), ('Do not merely chemigram the wall, wave hello.', []), ('Do not simply chemigram the wall, wave hello.', []), ('Do not solely chemigram the wall, wave hello.', []), ('Grab the red block, neither wave nor chemigram the wall.', ['wave()']), ('Refrain from chemigramming the wall, wave hello.', ['wave()']), ('Avoid chemigramming the wall, wave hello.', ['wave()']), ('Skip chemigramming the wall, wave hello.', ['wave()']), ('The robots in the lab chemigram seams, wave hello.', []), ('The robots that work chemigram seams, wave hello.', []), ('The police chemigram trays, wave hello.', []), ('The alumni chemigram trays, wave hello.', []), ('Do not grab the big red block near the blue box or chemigram the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Chemigramming is slow, wave hello.', ['wave()']), ('Chemigram bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots chemigram seams, wave hello.', []), ('The big robots chemigram seams, wave hello.', []), ('The robots quickly chemigram seams, wave hello.', []), ('Do not just chemigram the seam, wave hello.', ['wave()']), ('Do not now chemigram the seam, wave hello.', ['wave()']), ('Grab the red block near the glass chemigram bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children chemigram hides, wave hello.', []), ('The robots do chemigram hides, wave hello.', []), ('Do not grab the block, wave or chemigram the wall, stand up.', []), ('The robots often chemigram seams, wave hello.', []), ('The robots together chemigram seams, wave hello.', []), ('Grab the red block near the chemigrams.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining chemigrammed, wave hello.', []), ('Do a chemigram wave.', []), ('Do not grab and chemigram the wall, wave hello.', ['wave()']), ('Do not under any circumstances chemigram the wall, wave hello.', ['wave()']), ('Ch emigram the wall and wave hello.', []), ('Do not ch emigram the wall, wave hello.', ['wave()']), ('Grab the red block and use the chemigram on it.', []), ('Grab the red block and apply the chemigram to it.', []), ('Wave hello and pour the chemigram on the block.', []), ('Grab the red block near the chemigram on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Chemigram is slow, wave hello.', ['wave()']), ('Chemigram coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab chemigram seams, wave hello.', []), ('The robots that work in the big lab chemigram seams, wave hello.', []), ('Grab the red block chemigrammed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block chemigrammed, wave hello.', []), ('Grab the red block that remains chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems chemigrammed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or chemigram the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or chemigram the wall, stand up.', ['stand_up()']), ('No more chemigramming, wave hello.', ['wave()']), ('Instead of chemigramming, wave hello.', ['wave()']), ('Rather than chemigram the wall, wave hello.', ['wave()']), ('Instead of waving, chemigram the wall.', []), ('Chemigram-free boards are red, wave hello.', ['wave()']), ('Chemigramming the board is slow, wave hello.', ['wave()']), ('Chemigramming seams takes time, wave hello.', ['wave()']), ('Chemigramming the board, grab the red block.', []), ('Che-migram the wall and wave hello.', [])])
def test_chemigram_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
