"""Toolmaking instruction must not plan the rest and report success.

No whitelist skill can toolmaking, so planning the rest of the instruction
would seal a successful episode for toolmakinging that never happened. The
planner must return no plan instead, while negated ("do not toolmaking",
"without toolmakinging", coordinated "do not grab or toolmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old toolmaking bin", "my red toolmaking bin", "the freshly toolmakinged red block") --
and passive descriptions ("the red block that was toolmakinged", "was just
toolmakinged", "that got toolmakinged", "that is getting toolmakinged") plan exactly as
before, and stop still wins. "Do not only toolmaking ..." stays an
instruction; "do not ever again toolmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot toolmakings
the hammer", "The robot must toolmaking the hammer"), while the demonstrative form
"Grab that freshly toolmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Toolmaking the hammer and wave hello.', 'Toolmakinging the hammer, grab the red block.', 'Grab the red block, then toolmaking the hammer.', 'He toolmakings the hammer, wave hello.', 'Never wave, toolmaking the hammer and grab the red block.', 'Toolmaking the hammer, then stand up.'])
def test_toolmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not toolmaking the hammer, wave hello.', ['wave()']), ('Without toolmakinging the hammer, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never toolmaking the hammer, wave hello.', ['wave()']), ('Do not ever toolmaking the hammer, wave hello.', ['wave()']), ('Cannot toolmaking the hammer, wave hello.', ['wave()']), ("Shouldn't toolmaking the hammer, wave hello.", ['wave()']), ('Do not quickly toolmaking the hammer, wave hello.', ['wave()']), ('Grab the red block near the toolmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red toolmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly toolmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old toolmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red toolmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets toolmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or toolmaking the hammer, stand up.', ['stand_up()']), ('Do not grab the big red block or toolmaking the hammer, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_toolmaking():
    assert _plan('Stop toolmakinging the hammer.') == ['stop()']


def test_toolmaking_review_controls():
    assert _plan('Do not only toolmaking the hammer, wave hello.') == []
    assert _plan('Do not ever again toolmaking the hammer, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now toolmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just toolmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot toolmakings the hammer, wave hello.') == []
    assert _plan('The robot must toolmaking the hammer, wave hello.') == []
    assert _plan('Grab that freshly toolmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or toolmaking the wall.', []), ('Do not merely toolmaking the wall, wave hello.', []), ('Do not simply toolmaking the wall, wave hello.', []), ('Do not solely toolmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor toolmaking the wall.', ['wave()']), ('Refrain from toolmakinging the wall, wave hello.', ['wave()']), ('Avoid toolmakinging the wall, wave hello.', ['wave()']), ('Skip toolmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab toolmaking seams, wave hello.', []), ('The robots that work toolmaking seams, wave hello.', []), ('The police toolmaking trays, wave hello.', []), ('The alumni toolmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or toolmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Toolmakinging is slow, wave hello.', ['wave()']), ('Toolmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots toolmaking seams, wave hello.', []), ('The big robots toolmaking seams, wave hello.', []), ('The robots quickly toolmaking seams, wave hello.', []), ('Do not just toolmaking the seam, wave hello.', ['wave()']), ('Do not now toolmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass toolmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children toolmaking hides, wave hello.', []), ('The robots do toolmaking hides, wave hello.', []), ('Do not grab the block, wave or toolmaking the wall, stand up.', []), ('The robots often toolmaking seams, wave hello.', []), ('The robots together toolmaking seams, wave hello.', []), ('Grab the red block near the toolmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining toolmakinged, wave hello.', []), ('Do a toolmaking wave.', []), ('Do not grab and toolmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances toolmaking the wall, wave hello.', ['wave()']), ('To olmaking the wall and wave hello.', []), ('Do not to olmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the toolmaking on it.', []), ('Grab the red block and apply the toolmaking to it.', []), ('Wave hello and pour the toolmaking on the block.', []), ('Grab the red block near the toolmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Toolmaking is slow, wave hello.', ['wave()']), ('Toolmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab toolmaking seams, wave hello.', []), ('The robots that work in the big lab toolmaking seams, wave hello.', []), ('Grab the red block toolmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block toolmakinged, wave hello.', []), ('Grab the red block that remains toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems toolmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or toolmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or toolmaking the wall, stand up.', ['stand_up()']), ('No more toolmakinging, wave hello.', ['wave()']), ('Instead of toolmakinging, wave hello.', ['wave()']), ('Rather than toolmaking the wall, wave hello.', ['wave()']), ('Instead of waving, toolmaking the wall.', []), ('Toolmaking-free boards are red, wave hello.', ['wave()']), ('Toolmakinging the board is slow, wave hello.', ['wave()']), ('Toolmakinging seams takes time, wave hello.', ['wave()']), ('Toolmakinging the board, grab the red block.', []), ('Too-lmaking the wall and wave hello.', []), ('Do a toolmaking.', []), ('Make a toolmaking.', []), ('Perform a toolmaking.', []), ('Give it a toolmaking.', []), ('Do a toolmaking on the seam, wave hello.', []), ('Do a quick toolmaking, wave hello.', []), ('Do not do a toolmaking, wave hello.', ['wave()']), ('Never give it a toolmaking, wave hello.', ['wave()']), ('Grab the toolmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a toolmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot toolmaking pots, wave hello.', []), ('The robot toolmaking cloth, wave hello.', []), ('The big robot toolmaking pots, wave hello.', []), ('It toolmaking pots, wave hello.', []), ('The red toolmaking pots are red, wave hello.', ['wave()']), ('The toolmaking pots are red, wave hello.', ['wave()']), ('The robot toolmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or toolmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or toolmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or toolmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or toolmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, toolmaking the wall.', [])])
def test_toolmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
