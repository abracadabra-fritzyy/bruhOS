"""Serigraphy instruction must not plan the rest and report success.

No whitelist skill can serigraphy, so planning the rest of the instruction
would seal a successful episode for serigraphying that never happened. The
planner must return no plan instead, while negated ("do not serigraphy",
"without serigraphying", coordinated "do not grab or serigraphy"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old serigraphy bin", "my red serigraphy bin", "the freshly serigraphyed red block") --
and passive descriptions ("the red block that was serigraphyed", "was just
serigraphyed", "that got serigraphyed", "that is getting serigraphyed") plan exactly as
before, and stop still wins. "Do not only serigraphy ..." stays an
instruction; "do not ever again serigraphy ..." does not. The noun
exemption never covers a subject verb phrase ("The robot serigraphys
the sheet", "The robot must serigraphy the sheet"), while the demonstrative form
"Grab that freshly serigraphyed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Serigraphy the sheet and wave hello.', 'Serigraphying the sheet, grab the red block.', 'Grab the red block, then serigraphy the sheet.', 'He serigraphys the sheet, wave hello.', 'Never wave, serigraphy the sheet and grab the red block.', 'Serigraphy the sheet, then stand up.'])
def test_serigraphy_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not serigraphy the sheet, wave hello.', ['wave()']), ('Without serigraphying the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never serigraphy the sheet, wave hello.', ['wave()']), ('Do not ever serigraphy the sheet, wave hello.', ['wave()']), ('Cannot serigraphy the sheet, wave hello.', ['wave()']), ("Shouldn't serigraphy the sheet, wave hello.", ['wave()']), ('Do not quickly serigraphy the sheet, wave hello.', ['wave()']), ('Grab the red block near the serigraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red serigraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly serigraphyed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old serigraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red serigraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets serigraphyed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or serigraphy the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or serigraphy the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_serigraphy():
    assert _plan('Stop serigraphying the sheet.') == ['stop()']


def test_serigraphy_review_controls():
    assert _plan('Do not only serigraphy the sheet, wave hello.') == []
    assert _plan('Do not ever again serigraphy the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now serigraphyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just serigraphyed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot serigraphys the sheet, wave hello.') == []
    assert _plan('The robot must serigraphy the sheet, wave hello.') == []
    assert _plan('Grab that freshly serigraphyed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or serigraphy the wall.', []), ('Do not merely serigraphy the wall, wave hello.', []), ('Do not simply serigraphy the wall, wave hello.', []), ('Do not solely serigraphy the wall, wave hello.', []), ('Grab the red block, neither wave nor serigraphy the wall.', ['wave()']), ('Refrain from serigraphying the wall, wave hello.', ['wave()']), ('Avoid serigraphying the wall, wave hello.', ['wave()']), ('Skip serigraphying the wall, wave hello.', ['wave()']), ('The robots in the lab serigraphy seams, wave hello.', []), ('The robots that work serigraphy seams, wave hello.', []), ('The police serigraphy trays, wave hello.', []), ('The alumni serigraphy trays, wave hello.', []), ('Do not grab the big red block near the blue box or serigraphy the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Serigraphying is slow, wave hello.', ['wave()']), ('Serigraphy bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots serigraphy seams, wave hello.', []), ('The big robots serigraphy seams, wave hello.', []), ('The robots quickly serigraphy seams, wave hello.', []), ('Do not just serigraphy the seam, wave hello.', ['wave()']), ('Do not now serigraphy the seam, wave hello.', ['wave()']), ('Grab the red block near the glass serigraphy bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children serigraphy hides, wave hello.', []), ('The robots do serigraphy hides, wave hello.', []), ('Do not grab the block, wave or serigraphy the wall, stand up.', []), ('The robots often serigraphy seams, wave hello.', []), ('The robots together serigraphy seams, wave hello.', []), ('Grab the red block near the serigraphys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining serigraphyed, wave hello.', []), ('Do a serigraphy wave.', []), ('Do not grab and serigraphy the wall, wave hello.', ['wave()']), ('Do not under any circumstances serigraphy the wall, wave hello.', ['wave()']), ('Se rigraphy the wall and wave hello.', []), ('Do not se rigraphy the wall, wave hello.', ['wave()']), ('Grab the red block and use the serigraphy on it.', []), ('Grab the red block and apply the serigraphy to it.', []), ('Wave hello and pour the serigraphy on the block.', []), ('Grab the red block near the serigraphy on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Serigraphy is slow, wave hello.', ['wave()']), ('Serigraphy coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab serigraphy seams, wave hello.', []), ('The robots that work in the big lab serigraphy seams, wave hello.', []), ('Grab the red block serigraphyed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block serigraphyed, wave hello.', []), ('Grab the red block that remains serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems serigraphyed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or serigraphy the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or serigraphy the wall, stand up.', ['stand_up()']), ('No more serigraphying, wave hello.', ['wave()']), ('Instead of serigraphying, wave hello.', ['wave()']), ('Rather than serigraphy the wall, wave hello.', ['wave()']), ('Instead of waving, serigraphy the wall.', []), ('Serigraphy-free boards are red, wave hello.', ['wave()']), ('Serigraphying the board is slow, wave hello.', ['wave()']), ('Serigraphying seams takes time, wave hello.', ['wave()']), ('Serigraphying the board, grab the red block.', []), ('Ser-igraphy the wall and wave hello.', []), ('Do a serigraphy.', []), ('Make a serigraphy.', []), ('Perform a serigraphy.', []), ('Give it a serigraphy.', []), ('Do a serigraphy on the seam, wave hello.', []), ('Do a quick serigraphy, wave hello.', []), ('Do not do a serigraphy, wave hello.', ['wave()']), ('Never give it a serigraphy, wave hello.', ['wave()']), ('Grab the serigraphy bin.', ['walk_toward(target=box)', 'grab()']), ('Make a serigraphy bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot serigraphy pots, wave hello.', []), ('The robot serigraphy cloth, wave hello.', []), ('The big robot serigraphy pots, wave hello.', []), ('It serigraphy pots, wave hello.', []), ('The red serigraphy pots are red, wave hello.', ['wave()']), ('The serigraphy pots are red, wave hello.', ['wave()']), ('The robot serigraphy bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or serigraphy the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or serigraphy the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or serigraphy the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or serigraphy the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, serigraphy the wall.', [])])
def test_serigraphy_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
