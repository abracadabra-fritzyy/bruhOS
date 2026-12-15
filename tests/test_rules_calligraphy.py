"""Calligraphy instruction must not plan the rest and report success.

No whitelist skill can calligraphy, so planning the rest of the instruction
would seal a successful episode for calligraphying that never happened. The
planner must return no plan instead, while negated ("do not calligraphy",
"without calligraphying", coordinated "do not grab or calligraphy"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old calligraphy bin", "my red calligraphy bin", "the freshly calligraphyed red block") --
and passive descriptions ("the red block that was calligraphyed", "was just
calligraphyed", "that got calligraphyed", "that is getting calligraphyed") plan exactly as
before, and stop still wins. "Do not only calligraphy ..." stays an
instruction; "do not ever again calligraphy ..." does not. The noun
exemption never covers a subject verb phrase ("The robot calligraphys
the sheet", "The robot must calligraphy the sheet"), while the demonstrative form
"Grab that freshly calligraphyed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Calligraphy the sheet and wave hello.', 'Calligraphying the sheet, grab the red block.', 'Grab the red block, then calligraphy the sheet.', 'He calligraphys the sheet, wave hello.', 'Never wave, calligraphy the sheet and grab the red block.', 'Calligraphy the sheet, then stand up.'])
def test_calligraphy_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not calligraphy the sheet, wave hello.', ['wave()']), ('Without calligraphying the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never calligraphy the sheet, wave hello.', ['wave()']), ('Do not ever calligraphy the sheet, wave hello.', ['wave()']), ('Cannot calligraphy the sheet, wave hello.', ['wave()']), ("Shouldn't calligraphy the sheet, wave hello.", ['wave()']), ('Do not quickly calligraphy the sheet, wave hello.', ['wave()']), ('Grab the red block near the calligraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red calligraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly calligraphyed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old calligraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red calligraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets calligraphyed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or calligraphy the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or calligraphy the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_calligraphy():
    assert _plan('Stop calligraphying the sheet.') == ['stop()']


def test_calligraphy_review_controls():
    assert _plan('Do not only calligraphy the sheet, wave hello.') == []
    assert _plan('Do not ever again calligraphy the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now calligraphyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just calligraphyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot calligraphys the sheet, wave hello.') == []
    assert _plan('The robot must calligraphy the sheet, wave hello.') == []
    assert _plan('Grab that freshly calligraphyed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or calligraphy the wall.', []), ('Do not merely calligraphy the wall, wave hello.', []), ('Do not simply calligraphy the wall, wave hello.', []), ('Do not solely calligraphy the wall, wave hello.', []), ('Grab the red block, neither wave nor calligraphy the wall.', ['wave()']), ('Refrain from calligraphying the wall, wave hello.', ['wave()']), ('Avoid calligraphying the wall, wave hello.', ['wave()']), ('Skip calligraphying the wall, wave hello.', ['wave()']), ('The robots in the lab calligraphy seams, wave hello.', []), ('The robots that work calligraphy seams, wave hello.', []), ('The police calligraphy trays, wave hello.', []), ('The alumni calligraphy trays, wave hello.', []), ('Do not grab the big red block near the blue box or calligraphy the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Calligraphying is slow, wave hello.', ['wave()']), ('Calligraphy bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots calligraphy seams, wave hello.', []), ('The big robots calligraphy seams, wave hello.', []), ('The robots quickly calligraphy seams, wave hello.', []), ('Do not just calligraphy the seam, wave hello.', ['wave()']), ('Do not now calligraphy the seam, wave hello.', ['wave()']), ('Grab the red block near the glass calligraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children calligraphy hides, wave hello.', []), ('The robots do calligraphy hides, wave hello.', []), ('Do not grab the block, wave or calligraphy the wall, stand up.', []), ('The robots often calligraphy seams, wave hello.', []), ('The robots together calligraphy seams, wave hello.', []), ('Grab the red block near the calligraphys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining calligraphyed, wave hello.', []), ('Do a calligraphy wave.', []), ('Do not grab and calligraphy the wall, wave hello.', ['wave()']), ('Do not under any circumstances calligraphy the wall, wave hello.', ['wave()']), ('Ca lligraphy the wall and wave hello.', []), ('Do not ca lligraphy the wall, wave hello.', ['wave()']), ('Grab the red block and use the calligraphy on it.', []), ('Grab the red block and apply the calligraphy to it.', []), ('Wave hello and pour the calligraphy on the block.', []), ('Grab the red block near the calligraphy on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Calligraphy is slow, wave hello.', ['wave()']), ('Calligraphy coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab calligraphy seams, wave hello.', []), ('The robots that work in the big lab calligraphy seams, wave hello.', []), ('Grab the red block calligraphyed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block calligraphyed, wave hello.', []), ('Grab the red block that remains calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems calligraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or calligraphy the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or calligraphy the wall, stand up.', ['stand_up()']), ('No more calligraphying, wave hello.', ['wave()']), ('Instead of calligraphying, wave hello.', ['wave()']), ('Rather than calligraphy the wall, wave hello.', ['wave()']), ('Instead of waving, calligraphy the wall.', []), ('Calligraphy-free boards are red, wave hello.', ['wave()']), ('Calligraphying the board is slow, wave hello.', ['wave()']), ('Calligraphying seams takes time, wave hello.', ['wave()']), ('Calligraphying the board, grab the red block.', []), ('Cal-ligraphy the wall and wave hello.', []), ('Do a calligraphy.', []), ('Make a calligraphy.', []), ('Perform a calligraphy.', []), ('Give it a calligraphy.', []), ('Do a calligraphy on the seam, wave hello.', []), ('Do a quick calligraphy, wave hello.', []), ('Do not do a calligraphy, wave hello.', ['wave()']), ('Never give it a calligraphy, wave hello.', ['wave()']), ('Grab the calligraphy bin.', ['walk_toward(target=box)', 'grab()']), ('Make a calligraphy bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot calligraphy pots, wave hello.', []), ('The robot calligraphy cloth, wave hello.', []), ('The big robot calligraphy pots, wave hello.', []), ('It calligraphy pots, wave hello.', []), ('The red calligraphy pots are red, wave hello.', ['wave()']), ('The calligraphy pots are red, wave hello.', ['wave()']), ('The robot calligraphy bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or calligraphy the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or calligraphy the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or calligraphy the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or calligraphy the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, calligraphy the wall.', [])])
def test_calligraphy_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
