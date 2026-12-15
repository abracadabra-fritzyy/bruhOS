"""Sailmaking instruction must not plan the rest and report success.

No whitelist skill can sailmaking, so planning the rest of the instruction
would seal a successful episode for sailmakinging that never happened. The
planner must return no plan instead, while negated ("do not sailmaking",
"without sailmakinging", coordinated "do not grab or sailmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old sailmaking bin", "my red sailmaking bin", "the freshly sailmakinged red block") --
and passive descriptions ("the red block that was sailmakinged", "was just
sailmakinged", "that got sailmakinged", "that is getting sailmakinged") plan exactly as
before, and stop still wins. "Do not only sailmaking ..." stays an
instruction; "do not ever again sailmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot sailmakings
the sail", "The robot must sailmaking the sail"), while the demonstrative form
"Grab that freshly sailmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Sailmaking the sail and wave hello.', 'Sailmakinging the sail, grab the red block.', 'Grab the red block, then sailmaking the sail.', 'He sailmakings the sail, wave hello.', 'Never wave, sailmaking the sail and grab the red block.', 'Sailmaking the sail, then stand up.'])
def test_sailmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not sailmaking the sail, wave hello.', ['wave()']), ('Without sailmakinging the sail, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never sailmaking the sail, wave hello.', ['wave()']), ('Do not ever sailmaking the sail, wave hello.', ['wave()']), ('Cannot sailmaking the sail, wave hello.', ['wave()']), ("Shouldn't sailmaking the sail, wave hello.", ['wave()']), ('Do not quickly sailmaking the sail, wave hello.', ['wave()']), ('Grab the red block near the sailmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red sailmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly sailmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old sailmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red sailmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets sailmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or sailmaking the sail, stand up.', ['stand_up()']), ('Do not grab the big red block or sailmaking the sail, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_sailmaking():
    assert _plan('Stop sailmakinging the sail.') == ['stop()']


def test_sailmaking_review_controls():
    assert _plan('Do not only sailmaking the sail, wave hello.') == []
    assert _plan('Do not ever again sailmaking the sail, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now sailmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just sailmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot sailmakings the sail, wave hello.') == []
    assert _plan('The robot must sailmaking the sail, wave hello.') == []
    assert _plan('Grab that freshly sailmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or sailmaking the wall.', []), ('Do not merely sailmaking the wall, wave hello.', []), ('Do not simply sailmaking the wall, wave hello.', []), ('Do not solely sailmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor sailmaking the wall.', ['wave()']), ('Refrain from sailmakinging the wall, wave hello.', ['wave()']), ('Avoid sailmakinging the wall, wave hello.', ['wave()']), ('Skip sailmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab sailmaking seams, wave hello.', []), ('The robots that work sailmaking seams, wave hello.', []), ('The police sailmaking trays, wave hello.', []), ('The alumni sailmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or sailmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Sailmakinging is slow, wave hello.', ['wave()']), ('Sailmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots sailmaking seams, wave hello.', []), ('The big robots sailmaking seams, wave hello.', []), ('The robots quickly sailmaking seams, wave hello.', []), ('Do not just sailmaking the seam, wave hello.', ['wave()']), ('Do not now sailmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass sailmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children sailmaking hides, wave hello.', []), ('The robots do sailmaking hides, wave hello.', []), ('Do not grab the block, wave or sailmaking the wall, stand up.', []), ('The robots often sailmaking seams, wave hello.', []), ('The robots together sailmaking seams, wave hello.', []), ('Grab the red block near the sailmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining sailmakinged, wave hello.', []), ('Do a sailmaking wave.', []), ('Do not grab and sailmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances sailmaking the wall, wave hello.', ['wave()']), ('Sa ilmaking the wall and wave hello.', []), ('Do not sa ilmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the sailmaking on it.', []), ('Grab the red block and apply the sailmaking to it.', []), ('Wave hello and pour the sailmaking on the block.', []), ('Grab the red block near the sailmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Sailmaking is slow, wave hello.', ['wave()']), ('Sailmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab sailmaking seams, wave hello.', []), ('The robots that work in the big lab sailmaking seams, wave hello.', []), ('Grab the red block sailmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block sailmakinged, wave hello.', []), ('Grab the red block that remains sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems sailmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or sailmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or sailmaking the wall, stand up.', ['stand_up()']), ('No more sailmakinging, wave hello.', ['wave()']), ('Instead of sailmakinging, wave hello.', ['wave()']), ('Rather than sailmaking the wall, wave hello.', ['wave()']), ('Instead of waving, sailmaking the wall.', []), ('Sailmaking-free boards are red, wave hello.', ['wave()']), ('Sailmakinging the board is slow, wave hello.', ['wave()']), ('Sailmakinging seams takes time, wave hello.', ['wave()']), ('Sailmakinging the board, grab the red block.', []), ('Sai-lmaking the wall and wave hello.', []), ('Do a sailmaking.', []), ('Make a sailmaking.', []), ('Perform a sailmaking.', []), ('Give it a sailmaking.', []), ('Do a sailmaking on the seam, wave hello.', []), ('Do a quick sailmaking, wave hello.', []), ('Do not do a sailmaking, wave hello.', ['wave()']), ('Never give it a sailmaking, wave hello.', ['wave()']), ('Grab the sailmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a sailmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot sailmaking pots, wave hello.', []), ('The robot sailmaking cloth, wave hello.', []), ('The big robot sailmaking pots, wave hello.', []), ('It sailmaking pots, wave hello.', []), ('The red sailmaking pots are red, wave hello.', ['wave()']), ('The sailmaking pots are red, wave hello.', ['wave()']), ('The robot sailmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or sailmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or sailmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or sailmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or sailmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, sailmaking the wall.', [])])
def test_sailmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
