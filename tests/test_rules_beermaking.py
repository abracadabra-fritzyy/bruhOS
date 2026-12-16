"""Beermaking instruction must not plan the rest and report success.

No whitelist skill can beermaking, so planning the rest of the instruction
would seal a successful episode for beermakinging that never happened. The
planner must return no plan instead, while negated ("do not beermaking",
"without beermakinging", coordinated "do not grab or beermaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old beermaking bin", "my red beermaking bin", "the freshly beermakinged red block") --
and passive descriptions ("the red block that was beermakinged", "was just
beermakinged", "that got beermakinged", "that is getting beermakinged") plan exactly as
before, and stop still wins. "Do not only beermaking ..." stays an
instruction; "do not ever again beermaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot beermakings
the barrel", "The robot must beermaking the barrel"), while the demonstrative form
"Grab that freshly beermakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Beermaking the barrel and wave hello.', 'Beermakinging the barrel, grab the red block.', 'Grab the red block, then beermaking the barrel.', 'He beermakings the barrel, wave hello.', 'Never wave, beermaking the barrel and grab the red block.', 'Beermaking the barrel, then stand up.'])
def test_beermaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not beermaking the barrel, wave hello.', ['wave()']), ('Without beermakinging the barrel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never beermaking the barrel, wave hello.', ['wave()']), ('Do not ever beermaking the barrel, wave hello.', ['wave()']), ('Cannot beermaking the barrel, wave hello.', ['wave()']), ("Shouldn't beermaking the barrel, wave hello.", ['wave()']), ('Do not quickly beermaking the barrel, wave hello.', ['wave()']), ('Grab the red block near the beermaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red beermaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly beermakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old beermaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red beermaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets beermakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or beermaking the barrel, stand up.', ['stand_up()']), ('Do not grab the big red block or beermaking the barrel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_beermaking():
    assert _plan('Stop beermakinging the barrel.') == ['stop()']


def test_beermaking_review_controls():
    assert _plan('Do not only beermaking the barrel, wave hello.') == []
    assert _plan('Do not ever again beermaking the barrel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now beermakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just beermakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot beermakings the barrel, wave hello.') == []
    assert _plan('The robot must beermaking the barrel, wave hello.') == []
    assert _plan('Grab that freshly beermakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or beermaking the wall.', []), ('Do not merely beermaking the wall, wave hello.', []), ('Do not simply beermaking the wall, wave hello.', []), ('Do not solely beermaking the wall, wave hello.', []), ('Grab the red block, neither wave nor beermaking the wall.', ['wave()']), ('Refrain from beermakinging the wall, wave hello.', ['wave()']), ('Avoid beermakinging the wall, wave hello.', ['wave()']), ('Skip beermakinging the wall, wave hello.', ['wave()']), ('The robots in the lab beermaking seams, wave hello.', []), ('The robots that work beermaking seams, wave hello.', []), ('The police beermaking trays, wave hello.', []), ('The alumni beermaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or beermaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Beermakinging is slow, wave hello.', ['wave()']), ('Beermaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots beermaking seams, wave hello.', []), ('The big robots beermaking seams, wave hello.', []), ('The robots quickly beermaking seams, wave hello.', []), ('Do not just beermaking the seam, wave hello.', ['wave()']), ('Do not now beermaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass beermaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children beermaking hides, wave hello.', []), ('The robots do beermaking hides, wave hello.', []), ('Do not grab the block, wave or beermaking the wall, stand up.', []), ('The robots often beermaking seams, wave hello.', []), ('The robots together beermaking seams, wave hello.', []), ('Grab the red block near the beermakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining beermakinged, wave hello.', []), ('Do a beermaking wave.', []), ('Do not grab and beermaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances beermaking the wall, wave hello.', ['wave()']), ('Be ermaking the wall and wave hello.', []), ('Do not be ermaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the beermaking on it.', []), ('Grab the red block and apply the beermaking to it.', []), ('Wave hello and pour the beermaking on the block.', []), ('Grab the red block near the beermaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Beermaking is slow, wave hello.', ['wave()']), ('Beermaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab beermaking seams, wave hello.', []), ('The robots that work in the big lab beermaking seams, wave hello.', []), ('Grab the red block beermakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block beermakinged, wave hello.', []), ('Grab the red block that remains beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems beermakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or beermaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or beermaking the wall, stand up.', ['stand_up()']), ('No more beermakinging, wave hello.', ['wave()']), ('Instead of beermakinging, wave hello.', ['wave()']), ('Rather than beermaking the wall, wave hello.', ['wave()']), ('Instead of waving, beermaking the wall.', []), ('Beermaking-free boards are red, wave hello.', ['wave()']), ('Beermakinging the board is slow, wave hello.', ['wave()']), ('Beermakinging seams takes time, wave hello.', ['wave()']), ('Beermakinging the board, grab the red block.', []), ('Bee-rmaking the wall and wave hello.', []), ('Do a beermaking.', []), ('Make a beermaking.', []), ('Perform a beermaking.', []), ('Give it a beermaking.', []), ('Do a beermaking on the seam, wave hello.', []), ('Do a quick beermaking, wave hello.', []), ('Do not do a beermaking, wave hello.', ['wave()']), ('Never give it a beermaking, wave hello.', ['wave()']), ('Grab the beermaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a beermaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot beermaking pots, wave hello.', []), ('The robot beermaking cloth, wave hello.', []), ('The big robot beermaking pots, wave hello.', []), ('It beermaking pots, wave hello.', []), ('The red beermaking pots are red, wave hello.', ['wave()']), ('The beermaking pots are red, wave hello.', ['wave()']), ('The robot beermaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or beermaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or beermaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or beermaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or beermaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, beermaking the wall.', [])])
def test_beermaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
