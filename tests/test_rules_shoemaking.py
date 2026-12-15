"""Shoemaking instruction must not plan the rest and report success.

No whitelist skill can shoemaking, so planning the rest of the instruction
would seal a successful episode for shoemakinging that never happened. The
planner must return no plan instead, while negated ("do not shoemaking",
"without shoemakinging", coordinated "do not grab or shoemaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shoemaking bin", "my red shoemaking bin", "the freshly shoemakinged red block") --
and passive descriptions ("the red block that was shoemakinged", "was just
shoemakinged", "that got shoemakinged", "that is getting shoemakinged") plan exactly as
before, and stop still wins. "Do not only shoemaking ..." stays an
instruction; "do not ever again shoemaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shoemakings
the shoe", "The robot must shoemaking the shoe"), while the demonstrative form
"Grab that freshly shoemakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shoemaking the shoe and wave hello.', 'Shoemakinging the shoe, grab the red block.', 'Grab the red block, then shoemaking the shoe.', 'He shoemakings the shoe, wave hello.', 'Never wave, shoemaking the shoe and grab the red block.', 'Shoemaking the shoe, then stand up.'])
def test_shoemaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shoemaking the shoe, wave hello.', ['wave()']), ('Without shoemakinging the shoe, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shoemaking the shoe, wave hello.', ['wave()']), ('Do not ever shoemaking the shoe, wave hello.', ['wave()']), ('Cannot shoemaking the shoe, wave hello.', ['wave()']), ("Shouldn't shoemaking the shoe, wave hello.", ['wave()']), ('Do not quickly shoemaking the shoe, wave hello.', ['wave()']), ('Grab the red block near the shoemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shoemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shoemakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shoemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shoemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shoemakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shoemaking the shoe, stand up.', ['stand_up()']), ('Do not grab the big red block or shoemaking the shoe, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shoemaking():
    assert _plan('Stop shoemakinging the shoe.') == ['stop()']


def test_shoemaking_review_controls():
    assert _plan('Do not only shoemaking the shoe, wave hello.') == []
    assert _plan('Do not ever again shoemaking the shoe, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shoemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shoemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shoemakings the shoe, wave hello.') == []
    assert _plan('The robot must shoemaking the shoe, wave hello.') == []
    assert _plan('Grab that freshly shoemakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shoemaking the wall.', []), ('Do not merely shoemaking the wall, wave hello.', []), ('Do not simply shoemaking the wall, wave hello.', []), ('Do not solely shoemaking the wall, wave hello.', []), ('Grab the red block, neither wave nor shoemaking the wall.', ['wave()']), ('Refrain from shoemakinging the wall, wave hello.', ['wave()']), ('Avoid shoemakinging the wall, wave hello.', ['wave()']), ('Skip shoemakinging the wall, wave hello.', ['wave()']), ('The robots in the lab shoemaking seams, wave hello.', []), ('The robots that work shoemaking seams, wave hello.', []), ('The police shoemaking trays, wave hello.', []), ('The alumni shoemaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or shoemaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Shoemakinging is slow, wave hello.', ['wave()']), ('Shoemaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shoemaking seams, wave hello.', []), ('The big robots shoemaking seams, wave hello.', []), ('The robots quickly shoemaking seams, wave hello.', []), ('Do not just shoemaking the seam, wave hello.', ['wave()']), ('Do not now shoemaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shoemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shoemaking hides, wave hello.', []), ('The robots do shoemaking hides, wave hello.', []), ('Do not grab the block, wave or shoemaking the wall, stand up.', []), ('The robots often shoemaking seams, wave hello.', []), ('The robots together shoemaking seams, wave hello.', []), ('Grab the red block near the shoemakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining shoemakinged, wave hello.', []), ('Do a shoemaking wave.', []), ('Do not grab and shoemaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances shoemaking the wall, wave hello.', ['wave()']), ('Sh oemaking the wall and wave hello.', []), ('Do not sh oemaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the shoemaking on it.', []), ('Grab the red block and apply the shoemaking to it.', []), ('Wave hello and pour the shoemaking on the block.', []), ('Grab the red block near the shoemaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Shoemaking is slow, wave hello.', ['wave()']), ('Shoemaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab shoemaking seams, wave hello.', []), ('The robots that work in the big lab shoemaking seams, wave hello.', []), ('Grab the red block shoemakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block shoemakinged, wave hello.', []), ('Grab the red block that remains shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems shoemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or shoemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or shoemaking the wall, stand up.', ['stand_up()']), ('No more shoemakinging, wave hello.', ['wave()']), ('Instead of shoemakinging, wave hello.', ['wave()']), ('Rather than shoemaking the wall, wave hello.', ['wave()']), ('Instead of waving, shoemaking the wall.', []), ('Shoemaking-free boards are red, wave hello.', ['wave()']), ('Shoemakinging the board is slow, wave hello.', ['wave()']), ('Shoemakinging seams takes time, wave hello.', ['wave()']), ('Shoemakinging the board, grab the red block.', []), ('Sho-emaking the wall and wave hello.', []), ('Do a shoemaking.', []), ('Make a shoemaking.', []), ('Perform a shoemaking.', []), ('Give it a shoemaking.', []), ('Do a shoemaking on the seam, wave hello.', []), ('Do a quick shoemaking, wave hello.', []), ('Do not do a shoemaking, wave hello.', ['wave()']), ('Never give it a shoemaking, wave hello.', ['wave()']), ('Grab the shoemaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a shoemaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot shoemaking pots, wave hello.', []), ('The robot shoemaking cloth, wave hello.', []), ('The big robot shoemaking pots, wave hello.', []), ('It shoemaking pots, wave hello.', []), ('The red shoemaking pots are red, wave hello.', ['wave()']), ('The shoemaking pots are red, wave hello.', ['wave()']), ('The robot shoemaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or shoemaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or shoemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or shoemaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or shoemaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, shoemaking the wall.', [])])
def test_shoemaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
