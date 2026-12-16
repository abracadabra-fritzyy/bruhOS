"""Mapmaking instruction must not plan the rest and report success.

No whitelist skill can mapmaking, so planning the rest of the instruction
would seal a successful episode for mapmakinging that never happened. The
planner must return no plan instead, while negated ("do not mapmaking",
"without mapmakinging", coordinated "do not grab or mapmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old mapmaking bin", "my red mapmaking bin", "the freshly mapmakinged red block") --
and passive descriptions ("the red block that was mapmakinged", "was just
mapmakinged", "that got mapmakinged", "that is getting mapmakinged") plan exactly as
before, and stop still wins. "Do not only mapmaking ..." stays an
instruction; "do not ever again mapmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot mapmakings
the atlas", "The robot must mapmaking the atlas"), while the demonstrative form
"Grab that freshly mapmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Mapmaking the atlas and wave hello.', 'Mapmakinging the atlas, grab the red block.', 'Grab the red block, then mapmaking the atlas.', 'He mapmakings the atlas, wave hello.', 'Never wave, mapmaking the atlas and grab the red block.', 'Mapmaking the atlas, then stand up.'])
def test_mapmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not mapmaking the atlas, wave hello.', ['wave()']), ('Without mapmakinging the atlas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never mapmaking the atlas, wave hello.', ['wave()']), ('Do not ever mapmaking the atlas, wave hello.', ['wave()']), ('Cannot mapmaking the atlas, wave hello.', ['wave()']), ("Shouldn't mapmaking the atlas, wave hello.", ['wave()']), ('Do not quickly mapmaking the atlas, wave hello.', ['wave()']), ('Grab the red block near the mapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red mapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly mapmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old mapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red mapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets mapmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or mapmaking the atlas, stand up.', ['stand_up()']), ('Do not grab the big red block or mapmaking the atlas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_mapmaking():
    assert _plan('Stop mapmakinging the atlas.') == ['stop()']


def test_mapmaking_review_controls():
    assert _plan('Do not only mapmaking the atlas, wave hello.') == []
    assert _plan('Do not ever again mapmaking the atlas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now mapmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just mapmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot mapmakings the atlas, wave hello.') == []
    assert _plan('The robot must mapmaking the atlas, wave hello.') == []
    assert _plan('Grab that freshly mapmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or mapmaking the wall.', []), ('Do not merely mapmaking the wall, wave hello.', []), ('Do not simply mapmaking the wall, wave hello.', []), ('Do not solely mapmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor mapmaking the wall.', ['wave()']), ('Refrain from mapmakinging the wall, wave hello.', ['wave()']), ('Avoid mapmakinging the wall, wave hello.', ['wave()']), ('Skip mapmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab mapmaking seams, wave hello.', []), ('The robots that work mapmaking seams, wave hello.', []), ('The police mapmaking trays, wave hello.', []), ('The alumni mapmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or mapmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Mapmakinging is slow, wave hello.', ['wave()']), ('Mapmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots mapmaking seams, wave hello.', []), ('The big robots mapmaking seams, wave hello.', []), ('The robots quickly mapmaking seams, wave hello.', []), ('Do not just mapmaking the seam, wave hello.', ['wave()']), ('Do not now mapmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass mapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children mapmaking hides, wave hello.', []), ('The robots do mapmaking hides, wave hello.', []), ('Do not grab the block, wave or mapmaking the wall, stand up.', []), ('The robots often mapmaking seams, wave hello.', []), ('The robots together mapmaking seams, wave hello.', []), ('Grab the red block near the mapmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining mapmakinged, wave hello.', []), ('Do a mapmaking wave.', []), ('Do not grab and mapmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances mapmaking the wall, wave hello.', ['wave()']), ('Ma pmaking the wall and wave hello.', []), ('Do not ma pmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the mapmaking on it.', []), ('Grab the red block and apply the mapmaking to it.', []), ('Wave hello and pour the mapmaking on the block.', []), ('Grab the red block near the mapmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Mapmaking is slow, wave hello.', ['wave()']), ('Mapmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab mapmaking seams, wave hello.', []), ('The robots that work in the big lab mapmaking seams, wave hello.', []), ('Grab the red block mapmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block mapmakinged, wave hello.', []), ('Grab the red block that remains mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems mapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or mapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or mapmaking the wall, stand up.', ['stand_up()']), ('No more mapmakinging, wave hello.', ['wave()']), ('Instead of mapmakinging, wave hello.', ['wave()']), ('Rather than mapmaking the wall, wave hello.', ['wave()']), ('Instead of waving, mapmaking the wall.', []), ('Mapmaking-free boards are red, wave hello.', ['wave()']), ('Mapmakinging the board is slow, wave hello.', ['wave()']), ('Mapmakinging seams takes time, wave hello.', ['wave()']), ('Mapmakinging the board, grab the red block.', []), ('Map-making the wall and wave hello.', []), ('Do a mapmaking.', []), ('Make a mapmaking.', []), ('Perform a mapmaking.', []), ('Give it a mapmaking.', []), ('Do a mapmaking on the seam, wave hello.', []), ('Do a quick mapmaking, wave hello.', []), ('Do not do a mapmaking, wave hello.', ['wave()']), ('Never give it a mapmaking, wave hello.', ['wave()']), ('Grab the mapmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a mapmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot mapmaking pots, wave hello.', []), ('The robot mapmaking cloth, wave hello.', []), ('The big robot mapmaking pots, wave hello.', []), ('It mapmaking pots, wave hello.', []), ('The red mapmaking pots are red, wave hello.', ['wave()']), ('The mapmaking pots are red, wave hello.', ['wave()']), ('The robot mapmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or mapmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or mapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or mapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or mapmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, mapmaking the wall.', [])])
def test_mapmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
