"""Breadmaking instruction must not plan the rest and report success.

No whitelist skill can breadmaking, so planning the rest of the instruction
would seal a successful episode for breadmakinging that never happened. The
planner must return no plan instead, while negated ("do not breadmaking",
"without breadmakinging", coordinated "do not grab or breadmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old breadmaking bin", "my red breadmaking bin", "the freshly breadmakinged red block") --
and passive descriptions ("the red block that was breadmakinged", "was just
breadmakinged", "that got breadmakinged", "that is getting breadmakinged") plan exactly as
before, and stop still wins. "Do not only breadmaking ..." stays an
instruction; "do not ever again breadmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot breadmakings
the loaf", "The robot must breadmaking the loaf"), while the demonstrative form
"Grab that freshly breadmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Breadmaking the loaf and wave hello.', 'Breadmakinging the loaf, grab the red block.', 'Grab the red block, then breadmaking the loaf.', 'He breadmakings the loaf, wave hello.', 'Never wave, breadmaking the loaf and grab the red block.', 'Breadmaking the loaf, then stand up.'])
def test_breadmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not breadmaking the loaf, wave hello.', ['wave()']), ('Without breadmakinging the loaf, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never breadmaking the loaf, wave hello.', ['wave()']), ('Do not ever breadmaking the loaf, wave hello.', ['wave()']), ('Cannot breadmaking the loaf, wave hello.', ['wave()']), ("Shouldn't breadmaking the loaf, wave hello.", ['wave()']), ('Do not quickly breadmaking the loaf, wave hello.', ['wave()']), ('Grab the red block near the breadmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red breadmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly breadmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old breadmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red breadmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets breadmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or breadmaking the loaf, stand up.', ['stand_up()']), ('Do not grab the big red block or breadmaking the loaf, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_breadmaking():
    assert _plan('Stop breadmakinging the loaf.') == ['stop()']


def test_breadmaking_review_controls():
    assert _plan('Do not only breadmaking the loaf, wave hello.') == []
    assert _plan('Do not ever again breadmaking the loaf, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now breadmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just breadmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot breadmakings the loaf, wave hello.') == []
    assert _plan('The robot must breadmaking the loaf, wave hello.') == []
    assert _plan('Grab that freshly breadmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or breadmaking the wall.', []), ('Do not merely breadmaking the wall, wave hello.', []), ('Do not simply breadmaking the wall, wave hello.', []), ('Do not solely breadmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor breadmaking the wall.', ['wave()']), ('Refrain from breadmakinging the wall, wave hello.', ['wave()']), ('Avoid breadmakinging the wall, wave hello.', ['wave()']), ('Skip breadmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab breadmaking seams, wave hello.', []), ('The robots that work breadmaking seams, wave hello.', []), ('The police breadmaking trays, wave hello.', []), ('The alumni breadmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or breadmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Breadmakinging is slow, wave hello.', ['wave()']), ('Breadmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots breadmaking seams, wave hello.', []), ('The big robots breadmaking seams, wave hello.', []), ('The robots quickly breadmaking seams, wave hello.', []), ('Do not just breadmaking the seam, wave hello.', ['wave()']), ('Do not now breadmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass breadmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children breadmaking hides, wave hello.', []), ('The robots do breadmaking hides, wave hello.', []), ('Do not grab the block, wave or breadmaking the wall, stand up.', []), ('The robots often breadmaking seams, wave hello.', []), ('The robots together breadmaking seams, wave hello.', []), ('Grab the red block near the breadmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining breadmakinged, wave hello.', []), ('Do a breadmaking wave.', []), ('Do not grab and breadmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances breadmaking the wall, wave hello.', ['wave()']), ('Br eadmaking the wall and wave hello.', []), ('Do not br eadmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the breadmaking on it.', []), ('Grab the red block and apply the breadmaking to it.', []), ('Wave hello and pour the breadmaking on the block.', []), ('Grab the red block near the breadmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Breadmaking is slow, wave hello.', ['wave()']), ('Breadmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab breadmaking seams, wave hello.', []), ('The robots that work in the big lab breadmaking seams, wave hello.', []), ('Grab the red block breadmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block breadmakinged, wave hello.', []), ('Grab the red block that remains breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems breadmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or breadmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or breadmaking the wall, stand up.', ['stand_up()']), ('No more breadmakinging, wave hello.', ['wave()']), ('Instead of breadmakinging, wave hello.', ['wave()']), ('Rather than breadmaking the wall, wave hello.', ['wave()']), ('Instead of waving, breadmaking the wall.', []), ('Breadmaking-free boards are red, wave hello.', ['wave()']), ('Breadmakinging the board is slow, wave hello.', ['wave()']), ('Breadmakinging seams takes time, wave hello.', ['wave()']), ('Breadmakinging the board, grab the red block.', []), ('Bre-admaking the wall and wave hello.', []), ('Do a breadmaking.', []), ('Make a breadmaking.', []), ('Perform a breadmaking.', []), ('Give it a breadmaking.', []), ('Do a breadmaking on the seam, wave hello.', []), ('Do a quick breadmaking, wave hello.', []), ('Do not do a breadmaking, wave hello.', ['wave()']), ('Never give it a breadmaking, wave hello.', ['wave()']), ('Grab the breadmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a breadmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot breadmaking pots, wave hello.', []), ('The robot breadmaking cloth, wave hello.', []), ('The big robot breadmaking pots, wave hello.', []), ('It breadmaking pots, wave hello.', []), ('The red breadmaking pots are red, wave hello.', ['wave()']), ('The breadmaking pots are red, wave hello.', ['wave()']), ('The robot breadmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or breadmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or breadmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or breadmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or breadmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, breadmaking the wall.', [])])
def test_breadmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
