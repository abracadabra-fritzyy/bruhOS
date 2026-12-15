"""Ironmaking instruction must not plan the rest and report success.

No whitelist skill can ironmaking, so planning the rest of the instruction
would seal a successful episode for ironmakinging that never happened. The
planner must return no plan instead, while negated ("do not ironmaking",
"without ironmakinging", coordinated "do not grab or ironmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ironmaking bin", "my red ironmaking bin", "the freshly ironmakinged red block") --
and passive descriptions ("the red block that was ironmakinged", "was just
ironmakinged", "that got ironmakinged", "that is getting ironmakinged") plan exactly as
before, and stop still wins. "Do not only ironmaking ..." stays an
instruction; "do not ever again ironmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ironmakings
the gate", "The robot must ironmaking the gate"), while the demonstrative form
"Grab that freshly ironmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ironmaking the gate and wave hello.', 'Ironmakinging the gate, grab the red block.', 'Grab the red block, then ironmaking the gate.', 'He ironmakings the gate, wave hello.', 'Never wave, ironmaking the gate and grab the red block.', 'Ironmaking the gate, then stand up.'])
def test_ironmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ironmaking the gate, wave hello.', ['wave()']), ('Without ironmakinging the gate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ironmaking the gate, wave hello.', ['wave()']), ('Do not ever ironmaking the gate, wave hello.', ['wave()']), ('Cannot ironmaking the gate, wave hello.', ['wave()']), ("Shouldn't ironmaking the gate, wave hello.", ['wave()']), ('Do not quickly ironmaking the gate, wave hello.', ['wave()']), ('Grab the red block near the ironmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ironmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ironmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ironmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ironmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ironmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ironmaking the gate, stand up.', ['stand_up()']), ('Do not grab the big red block or ironmaking the gate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ironmaking():
    assert _plan('Stop ironmakinging the gate.') == ['stop()']


def test_ironmaking_review_controls():
    assert _plan('Do not only ironmaking the gate, wave hello.') == []
    assert _plan('Do not ever again ironmaking the gate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ironmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ironmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ironmakings the gate, wave hello.') == []
    assert _plan('The robot must ironmaking the gate, wave hello.') == []
    assert _plan('Grab that freshly ironmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ironmaking the wall.', []), ('Do not merely ironmaking the wall, wave hello.', []), ('Do not simply ironmaking the wall, wave hello.', []), ('Do not solely ironmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor ironmaking the wall.', ['wave()']), ('Refrain from ironmakinging the wall, wave hello.', ['wave()']), ('Avoid ironmakinging the wall, wave hello.', ['wave()']), ('Skip ironmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab ironmaking seams, wave hello.', []), ('The robots that work ironmaking seams, wave hello.', []), ('The police ironmaking trays, wave hello.', []), ('The alumni ironmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or ironmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Ironmakinging is slow, wave hello.', ['wave()']), ('Ironmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ironmaking seams, wave hello.', []), ('The big robots ironmaking seams, wave hello.', []), ('The robots quickly ironmaking seams, wave hello.', []), ('Do not just ironmaking the seam, wave hello.', ['wave()']), ('Do not now ironmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ironmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ironmaking hides, wave hello.', []), ('The robots do ironmaking hides, wave hello.', []), ('Do not grab the block, wave or ironmaking the wall, stand up.', []), ('The robots often ironmaking seams, wave hello.', []), ('The robots together ironmaking seams, wave hello.', []), ('Grab the red block near the ironmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ironmakinged, wave hello.', []), ('Do a ironmaking wave.', []), ('Do not grab and ironmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances ironmaking the wall, wave hello.', ['wave()']), ('Ir onmaking the wall and wave hello.', []), ('Do not ir onmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the ironmaking on it.', []), ('Grab the red block and apply the ironmaking to it.', []), ('Wave hello and pour the ironmaking on the block.', []), ('Grab the red block near the ironmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ironmaking is slow, wave hello.', ['wave()']), ('Ironmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ironmaking seams, wave hello.', []), ('The robots that work in the big lab ironmaking seams, wave hello.', []), ('Grab the red block ironmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ironmakinged, wave hello.', []), ('Grab the red block that remains ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ironmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ironmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ironmaking the wall, stand up.', ['stand_up()']), ('No more ironmakinging, wave hello.', ['wave()']), ('Instead of ironmakinging, wave hello.', ['wave()']), ('Rather than ironmaking the wall, wave hello.', ['wave()']), ('Instead of waving, ironmaking the wall.', []), ('Ironmaking-free boards are red, wave hello.', ['wave()']), ('Ironmakinging the board is slow, wave hello.', ['wave()']), ('Ironmakinging seams takes time, wave hello.', ['wave()']), ('Ironmakinging the board, grab the red block.', []), ('Iro-nmaking the wall and wave hello.', []), ('Do a ironmaking.', []), ('Make a ironmaking.', []), ('Perform a ironmaking.', []), ('Give it a ironmaking.', []), ('Do a ironmaking on the seam, wave hello.', []), ('Do a quick ironmaking, wave hello.', []), ('Do not do a ironmaking, wave hello.', ['wave()']), ('Never give it a ironmaking, wave hello.', ['wave()']), ('Grab the ironmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a ironmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot ironmaking pots, wave hello.', []), ('The robot ironmaking cloth, wave hello.', []), ('The big robot ironmaking pots, wave hello.', []), ('It ironmaking pots, wave hello.', []), ('The red ironmaking pots are red, wave hello.', ['wave()']), ('The ironmaking pots are red, wave hello.', ['wave()']), ('The robot ironmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or ironmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or ironmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or ironmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or ironmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, ironmaking the wall.', [])])
def test_ironmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
