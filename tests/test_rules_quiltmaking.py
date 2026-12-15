"""Quiltmaking instruction must not plan the rest and report success.

No whitelist skill can quiltmaking, so planning the rest of the instruction
would seal a successful episode for quiltmakinging that never happened. The
planner must return no plan instead, while negated ("do not quiltmaking",
"without quiltmakinging", coordinated "do not grab or quiltmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old quiltmaking bin", "my red quiltmaking bin", "the freshly quiltmakinged red block") --
and passive descriptions ("the red block that was quiltmakinged", "was just
quiltmakinged", "that got quiltmakinged", "that is getting quiltmakinged") plan exactly as
before, and stop still wins. "Do not only quiltmaking ..." stays an
instruction; "do not ever again quiltmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot quiltmakings
the blanket", "The robot must quiltmaking the blanket"), while the demonstrative form
"Grab that freshly quiltmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Quiltmaking the blanket and wave hello.', 'Quiltmakinging the blanket, grab the red block.', 'Grab the red block, then quiltmaking the blanket.', 'He quiltmakings the blanket, wave hello.', 'Never wave, quiltmaking the blanket and grab the red block.', 'Quiltmaking the blanket, then stand up.'])
def test_quiltmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not quiltmaking the blanket, wave hello.', ['wave()']), ('Without quiltmakinging the blanket, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never quiltmaking the blanket, wave hello.', ['wave()']), ('Do not ever quiltmaking the blanket, wave hello.', ['wave()']), ('Cannot quiltmaking the blanket, wave hello.', ['wave()']), ("Shouldn't quiltmaking the blanket, wave hello.", ['wave()']), ('Do not quickly quiltmaking the blanket, wave hello.', ['wave()']), ('Grab the red block near the quiltmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red quiltmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly quiltmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old quiltmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red quiltmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets quiltmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or quiltmaking the blanket, stand up.', ['stand_up()']), ('Do not grab the big red block or quiltmaking the blanket, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_quiltmaking():
    assert _plan('Stop quiltmakinging the blanket.') == ['stop()']


def test_quiltmaking_review_controls():
    assert _plan('Do not only quiltmaking the blanket, wave hello.') == []
    assert _plan('Do not ever again quiltmaking the blanket, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now quiltmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just quiltmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot quiltmakings the blanket, wave hello.') == []
    assert _plan('The robot must quiltmaking the blanket, wave hello.') == []
    assert _plan('Grab that freshly quiltmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or quiltmaking the wall.', []), ('Do not merely quiltmaking the wall, wave hello.', []), ('Do not simply quiltmaking the wall, wave hello.', []), ('Do not solely quiltmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor quiltmaking the wall.', ['wave()']), ('Refrain from quiltmakinging the wall, wave hello.', ['wave()']), ('Avoid quiltmakinging the wall, wave hello.', ['wave()']), ('Skip quiltmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab quiltmaking seams, wave hello.', []), ('The robots that work quiltmaking seams, wave hello.', []), ('The police quiltmaking trays, wave hello.', []), ('The alumni quiltmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or quiltmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Quiltmakinging is slow, wave hello.', ['wave()']), ('Quiltmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots quiltmaking seams, wave hello.', []), ('The big robots quiltmaking seams, wave hello.', []), ('The robots quickly quiltmaking seams, wave hello.', []), ('Do not just quiltmaking the seam, wave hello.', ['wave()']), ('Do not now quiltmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass quiltmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children quiltmaking hides, wave hello.', []), ('The robots do quiltmaking hides, wave hello.', []), ('Do not grab the block, wave or quiltmaking the wall, stand up.', []), ('The robots often quiltmaking seams, wave hello.', []), ('The robots together quiltmaking seams, wave hello.', []), ('Grab the red block near the quiltmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining quiltmakinged, wave hello.', []), ('Do a quiltmaking wave.', []), ('Do not grab and quiltmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances quiltmaking the wall, wave hello.', ['wave()']), ('Qu iltmaking the wall and wave hello.', []), ('Do not qu iltmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the quiltmaking on it.', []), ('Grab the red block and apply the quiltmaking to it.', []), ('Wave hello and pour the quiltmaking on the block.', []), ('Grab the red block near the quiltmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Quiltmaking is slow, wave hello.', ['wave()']), ('Quiltmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab quiltmaking seams, wave hello.', []), ('The robots that work in the big lab quiltmaking seams, wave hello.', []), ('Grab the red block quiltmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block quiltmakinged, wave hello.', []), ('Grab the red block that remains quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems quiltmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or quiltmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or quiltmaking the wall, stand up.', ['stand_up()']), ('No more quiltmakinging, wave hello.', ['wave()']), ('Instead of quiltmakinging, wave hello.', ['wave()']), ('Rather than quiltmaking the wall, wave hello.', ['wave()']), ('Instead of waving, quiltmaking the wall.', []), ('Quiltmaking-free boards are red, wave hello.', ['wave()']), ('Quiltmakinging the board is slow, wave hello.', ['wave()']), ('Quiltmakinging seams takes time, wave hello.', ['wave()']), ('Quiltmakinging the board, grab the red block.', []), ('Qui-ltmaking the wall and wave hello.', []), ('Do a quiltmaking.', []), ('Make a quiltmaking.', []), ('Perform a quiltmaking.', []), ('Give it a quiltmaking.', []), ('Do a quiltmaking on the seam, wave hello.', []), ('Do a quick quiltmaking, wave hello.', []), ('Do not do a quiltmaking, wave hello.', ['wave()']), ('Never give it a quiltmaking, wave hello.', ['wave()']), ('Grab the quiltmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a quiltmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot quiltmaking pots, wave hello.', []), ('The robot quiltmaking cloth, wave hello.', []), ('The big robot quiltmaking pots, wave hello.', []), ('It quiltmaking pots, wave hello.', []), ('The red quiltmaking pots are red, wave hello.', ['wave()']), ('The quiltmaking pots are red, wave hello.', ['wave()']), ('The robot quiltmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or quiltmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or quiltmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or quiltmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or quiltmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, quiltmaking the wall.', [])])
def test_quiltmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
