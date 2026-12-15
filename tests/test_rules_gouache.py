"""Gouache instruction must not plan the rest and report success.

No whitelist skill can gouache, so planning the rest of the instruction
would seal a successful episode for gouacheing that never happened. The
planner must return no plan instead, while negated ("do not gouache",
"without gouacheing", coordinated "do not grab or gouache"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old gouache bin", "my red gouache bin", "the freshly gouacheed red block") --
and passive descriptions ("the red block that was gouacheed", "was just
gouacheed", "that got gouacheed", "that is getting gouacheed") plan exactly as
before, and stop still wins. "Do not only gouache ..." stays an
instruction; "do not ever again gouache ..." does not. The noun
exemption never covers a subject verb phrase ("The robot gouaches
the sheet", "The robot must gouache the sheet"), while the demonstrative form
"Grab that freshly gouacheed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Gouache the sheet and wave hello.', 'Gouacheing the sheet, grab the red block.', 'Grab the red block, then gouache the sheet.', 'He gouaches the sheet, wave hello.', 'Never wave, gouache the sheet and grab the red block.', 'Gouache the sheet, then stand up.'])
def test_gouache_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not gouache the sheet, wave hello.', ['wave()']), ('Without gouacheing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never gouache the sheet, wave hello.', ['wave()']), ('Do not ever gouache the sheet, wave hello.', ['wave()']), ('Cannot gouache the sheet, wave hello.', ['wave()']), ("Shouldn't gouache the sheet, wave hello.", ['wave()']), ('Do not quickly gouache the sheet, wave hello.', ['wave()']), ('Grab the red block near the gouache bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red gouache bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly gouacheed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old gouache bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red gouache bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets gouacheed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or gouache the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or gouache the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_gouache():
    assert _plan('Stop gouacheing the sheet.') == ['stop()']


def test_gouache_review_controls():
    assert _plan('Do not only gouache the sheet, wave hello.') == []
    assert _plan('Do not ever again gouache the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now gouacheed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just gouacheed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot gouaches the sheet, wave hello.') == []
    assert _plan('The robot must gouache the sheet, wave hello.') == []
    assert _plan('Grab that freshly gouacheed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or gouache the wall.', []), ('Do not merely gouache the wall, wave hello.', []), ('Do not simply gouache the wall, wave hello.', []), ('Do not solely gouache the wall, wave hello.', []), ('Grab the red block, neither wave nor gouache the wall.', ['wave()']), ('Refrain from gouacheing the wall, wave hello.', ['wave()']), ('Avoid gouacheing the wall, wave hello.', ['wave()']), ('Skip gouacheing the wall, wave hello.', ['wave()']), ('The robots in the lab gouache seams, wave hello.', []), ('The robots that work gouache seams, wave hello.', []), ('The police gouache trays, wave hello.', []), ('The alumni gouache trays, wave hello.', []), ('Do not grab the big red block near the blue box or gouache the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Gouacheing is slow, wave hello.', ['wave()']), ('Gouache bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots gouache seams, wave hello.', []), ('The big robots gouache seams, wave hello.', []), ('The robots quickly gouache seams, wave hello.', []), ('Do not just gouache the seam, wave hello.', ['wave()']), ('Do not now gouache the seam, wave hello.', ['wave()']), ('Grab the red block near the glass gouache bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children gouache hides, wave hello.', []), ('The robots do gouache hides, wave hello.', []), ('Do not grab the block, wave or gouache the wall, stand up.', []), ('The robots often gouache seams, wave hello.', []), ('The robots together gouache seams, wave hello.', []), ('Grab the red block near the gouaches.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining gouacheed, wave hello.', []), ('Do a gouache wave.', []), ('Do not grab and gouache the wall, wave hello.', ['wave()']), ('Do not under any circumstances gouache the wall, wave hello.', ['wave()']), ('Go uache the wall and wave hello.', []), ('Do not go uache the wall, wave hello.', ['wave()']), ('Grab the red block and use the gouache on it.', []), ('Grab the red block and apply the gouache to it.', []), ('Wave hello and pour the gouache on the block.', []), ('Grab the red block near the gouache on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Gouache is slow, wave hello.', ['wave()']), ('Gouache coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab gouache seams, wave hello.', []), ('The robots that work in the big lab gouache seams, wave hello.', []), ('Grab the red block gouacheed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block gouacheed, wave hello.', []), ('Grab the red block that remains gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems gouacheed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or gouache the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or gouache the wall, stand up.', ['stand_up()']), ('No more gouacheing, wave hello.', ['wave()']), ('Instead of gouacheing, wave hello.', ['wave()']), ('Rather than gouache the wall, wave hello.', ['wave()']), ('Instead of waving, gouache the wall.', []), ('Gouache-free boards are red, wave hello.', ['wave()']), ('Gouacheing the board is slow, wave hello.', ['wave()']), ('Gouacheing seams takes time, wave hello.', ['wave()']), ('Gouacheing the board, grab the red block.', []), ('Gou-ache the wall and wave hello.', []), ('Do a gouache.', []), ('Make a gouache.', []), ('Perform a gouache.', []), ('Give it a gouache.', []), ('Do a gouache on the seam, wave hello.', []), ('Do a quick gouache, wave hello.', []), ('Do not do a gouache, wave hello.', ['wave()']), ('Never give it a gouache, wave hello.', ['wave()']), ('Grab the gouache bin.', ['walk_toward(target=box)', 'grab()']), ('Make a gouache bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot gouache pots, wave hello.', []), ('The robot gouache cloth, wave hello.', []), ('The big robot gouache pots, wave hello.', []), ('It gouache pots, wave hello.', []), ('The red gouache pots are red, wave hello.', ['wave()']), ('The gouache pots are red, wave hello.', ['wave()']), ('The robot gouache bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or gouache the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or gouache the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or gouache the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or gouache the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, gouache the wall.', [])])
def test_gouache_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
