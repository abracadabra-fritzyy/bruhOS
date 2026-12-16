"""Brickmaking instruction must not plan the rest and report success.

No whitelist skill can brickmaking, so planning the rest of the instruction
would seal a successful episode for brickmakinging that never happened. The
planner must return no plan instead, while negated ("do not brickmaking",
"without brickmakinging", coordinated "do not grab or brickmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old brickmaking bin", "my red brickmaking bin", "the freshly brickmakinged red block") --
and passive descriptions ("the red block that was brickmakinged", "was just
brickmakinged", "that got brickmakinged", "that is getting brickmakinged") plan exactly as
before, and stop still wins. "Do not only brickmaking ..." stays an
instruction; "do not ever again brickmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot brickmakings
the mold", "The robot must brickmaking the mold"), while the demonstrative form
"Grab that freshly brickmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Brickmaking the mold and wave hello.', 'Brickmakinging the mold, grab the red block.', 'Grab the red block, then brickmaking the mold.', 'He brickmakings the mold, wave hello.', 'Never wave, brickmaking the mold and grab the red block.', 'Brickmaking the mold, then stand up.'])
def test_brickmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not brickmaking the mold, wave hello.', ['wave()']), ('Without brickmakinging the mold, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never brickmaking the mold, wave hello.', ['wave()']), ('Do not ever brickmaking the mold, wave hello.', ['wave()']), ('Cannot brickmaking the mold, wave hello.', ['wave()']), ("Shouldn't brickmaking the mold, wave hello.", ['wave()']), ('Do not quickly brickmaking the mold, wave hello.', ['wave()']), ('Grab the red block near the brickmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red brickmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly brickmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old brickmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red brickmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets brickmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or brickmaking the mold, stand up.', ['stand_up()']), ('Do not grab the big red block or brickmaking the mold, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_brickmaking():
    assert _plan('Stop brickmakinging the mold.') == ['stop()']


def test_brickmaking_review_controls():
    assert _plan('Do not only brickmaking the mold, wave hello.') == []
    assert _plan('Do not ever again brickmaking the mold, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now brickmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just brickmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot brickmakings the mold, wave hello.') == []
    assert _plan('The robot must brickmaking the mold, wave hello.') == []
    assert _plan('Grab that freshly brickmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or brickmaking the wall.', []), ('Do not merely brickmaking the wall, wave hello.', []), ('Do not simply brickmaking the wall, wave hello.', []), ('Do not solely brickmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor brickmaking the wall.', ['wave()']), ('Refrain from brickmakinging the wall, wave hello.', ['wave()']), ('Avoid brickmakinging the wall, wave hello.', ['wave()']), ('Skip brickmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab brickmaking seams, wave hello.', []), ('The robots that work brickmaking seams, wave hello.', []), ('The police brickmaking trays, wave hello.', []), ('The alumni brickmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or brickmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Brickmakinging is slow, wave hello.', ['wave()']), ('Brickmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots brickmaking seams, wave hello.', []), ('The big robots brickmaking seams, wave hello.', []), ('The robots quickly brickmaking seams, wave hello.', []), ('Do not just brickmaking the seam, wave hello.', ['wave()']), ('Do not now brickmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass brickmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children brickmaking hides, wave hello.', []), ('The robots do brickmaking hides, wave hello.', []), ('Do not grab the block, wave or brickmaking the wall, stand up.', []), ('The robots often brickmaking seams, wave hello.', []), ('The robots together brickmaking seams, wave hello.', []), ('Grab the red block near the brickmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining brickmakinged, wave hello.', []), ('Do a brickmaking wave.', []), ('Do not grab and brickmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances brickmaking the wall, wave hello.', ['wave()']), ('Br ickmaking the wall and wave hello.', []), ('Do not br ickmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the brickmaking on it.', []), ('Grab the red block and apply the brickmaking to it.', []), ('Wave hello and pour the brickmaking on the block.', []), ('Grab the red block near the brickmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Brickmaking is slow, wave hello.', ['wave()']), ('Brickmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab brickmaking seams, wave hello.', []), ('The robots that work in the big lab brickmaking seams, wave hello.', []), ('Grab the red block brickmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block brickmakinged, wave hello.', []), ('Grab the red block that remains brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems brickmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or brickmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or brickmaking the wall, stand up.', ['stand_up()']), ('No more brickmakinging, wave hello.', ['wave()']), ('Instead of brickmakinging, wave hello.', ['wave()']), ('Rather than brickmaking the wall, wave hello.', ['wave()']), ('Instead of waving, brickmaking the wall.', []), ('Brickmaking-free boards are red, wave hello.', ['wave()']), ('Brickmakinging the board is slow, wave hello.', ['wave()']), ('Brickmakinging seams takes time, wave hello.', ['wave()']), ('Brickmakinging the board, grab the red block.', []), ('Bri-ckmaking the wall and wave hello.', []), ('Do a brickmaking.', []), ('Make a brickmaking.', []), ('Perform a brickmaking.', []), ('Give it a brickmaking.', []), ('Do a brickmaking on the seam, wave hello.', []), ('Do a quick brickmaking, wave hello.', []), ('Do not do a brickmaking, wave hello.', ['wave()']), ('Never give it a brickmaking, wave hello.', ['wave()']), ('Grab the brickmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a brickmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot brickmaking pots, wave hello.', []), ('The robot brickmaking cloth, wave hello.', []), ('The big robot brickmaking pots, wave hello.', []), ('It brickmaking pots, wave hello.', []), ('The red brickmaking pots are red, wave hello.', ['wave()']), ('The brickmaking pots are red, wave hello.', ['wave()']), ('The robot brickmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or brickmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or brickmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or brickmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or brickmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, brickmaking the wall.', [])])
def test_brickmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
