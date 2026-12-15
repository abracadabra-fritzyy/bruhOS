"""Ropemaking instruction must not plan the rest and report success.

No whitelist skill can ropemaking, so planning the rest of the instruction
would seal a successful episode for ropemakinging that never happened. The
planner must return no plan instead, while negated ("do not ropemaking",
"without ropemakinging", coordinated "do not grab or ropemaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old ropemaking bin", "my red ropemaking bin", "the freshly ropemakinged red block") --
and passive descriptions ("the red block that was ropemakinged", "was just
ropemakinged", "that got ropemakinged", "that is getting ropemakinged") plan exactly as
before, and stop still wins. "Do not only ropemaking ..." stays an
instruction; "do not ever again ropemaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot ropemakings
the rope", "The robot must ropemaking the rope"), while the demonstrative form
"Grab that freshly ropemakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Ropemaking the rope and wave hello.', 'Ropemakinging the rope, grab the red block.', 'Grab the red block, then ropemaking the rope.', 'He ropemakings the rope, wave hello.', 'Never wave, ropemaking the rope and grab the red block.', 'Ropemaking the rope, then stand up.'])
def test_ropemaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ropemaking the rope, wave hello.', ['wave()']), ('Without ropemakinging the rope, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never ropemaking the rope, wave hello.', ['wave()']), ('Do not ever ropemaking the rope, wave hello.', ['wave()']), ('Cannot ropemaking the rope, wave hello.', ['wave()']), ("Shouldn't ropemaking the rope, wave hello.", ['wave()']), ('Do not quickly ropemaking the rope, wave hello.', ['wave()']), ('Grab the red block near the ropemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red ropemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly ropemakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old ropemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red ropemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets ropemakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or ropemaking the rope, stand up.', ['stand_up()']), ('Do not grab the big red block or ropemaking the rope, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_ropemaking():
    assert _plan('Stop ropemakinging the rope.') == ['stop()']


def test_ropemaking_review_controls():
    assert _plan('Do not only ropemaking the rope, wave hello.') == []
    assert _plan('Do not ever again ropemaking the rope, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now ropemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just ropemakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot ropemakings the rope, wave hello.') == []
    assert _plan('The robot must ropemaking the rope, wave hello.') == []
    assert _plan('Grab that freshly ropemakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or ropemaking the wall.', []), ('Do not merely ropemaking the wall, wave hello.', []), ('Do not simply ropemaking the wall, wave hello.', []), ('Do not solely ropemaking the wall, wave hello.', []), ('Grab the red block, neither wave nor ropemaking the wall.', ['wave()']), ('Refrain from ropemakinging the wall, wave hello.', ['wave()']), ('Avoid ropemakinging the wall, wave hello.', ['wave()']), ('Skip ropemakinging the wall, wave hello.', ['wave()']), ('The robots in the lab ropemaking seams, wave hello.', []), ('The robots that work ropemaking seams, wave hello.', []), ('The police ropemaking trays, wave hello.', []), ('The alumni ropemaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or ropemaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Ropemakinging is slow, wave hello.', ['wave()']), ('Ropemaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots ropemaking seams, wave hello.', []), ('The big robots ropemaking seams, wave hello.', []), ('The robots quickly ropemaking seams, wave hello.', []), ('Do not just ropemaking the seam, wave hello.', ['wave()']), ('Do not now ropemaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass ropemaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children ropemaking hides, wave hello.', []), ('The robots do ropemaking hides, wave hello.', []), ('Do not grab the block, wave or ropemaking the wall, stand up.', []), ('The robots often ropemaking seams, wave hello.', []), ('The robots together ropemaking seams, wave hello.', []), ('Grab the red block near the ropemakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining ropemakinged, wave hello.', []), ('Do a ropemaking wave.', []), ('Do not grab and ropemaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances ropemaking the wall, wave hello.', ['wave()']), ('Ro pemaking the wall and wave hello.', []), ('Do not ro pemaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the ropemaking on it.', []), ('Grab the red block and apply the ropemaking to it.', []), ('Wave hello and pour the ropemaking on the block.', []), ('Grab the red block near the ropemaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Ropemaking is slow, wave hello.', ['wave()']), ('Ropemaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab ropemaking seams, wave hello.', []), ('The robots that work in the big lab ropemaking seams, wave hello.', []), ('Grab the red block ropemakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block ropemakinged, wave hello.', []), ('Grab the red block that remains ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems ropemakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or ropemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or ropemaking the wall, stand up.', ['stand_up()']), ('No more ropemakinging, wave hello.', ['wave()']), ('Instead of ropemakinging, wave hello.', ['wave()']), ('Rather than ropemaking the wall, wave hello.', ['wave()']), ('Instead of waving, ropemaking the wall.', []), ('Ropemaking-free boards are red, wave hello.', ['wave()']), ('Ropemakinging the board is slow, wave hello.', ['wave()']), ('Ropemakinging seams takes time, wave hello.', ['wave()']), ('Ropemakinging the board, grab the red block.', []), ('Rop-emaking the wall and wave hello.', []), ('Do a ropemaking.', []), ('Make a ropemaking.', []), ('Perform a ropemaking.', []), ('Give it a ropemaking.', []), ('Do a ropemaking on the seam, wave hello.', []), ('Do a quick ropemaking, wave hello.', []), ('Do not do a ropemaking, wave hello.', ['wave()']), ('Never give it a ropemaking, wave hello.', ['wave()']), ('Grab the ropemaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a ropemaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot ropemaking pots, wave hello.', []), ('The robot ropemaking cloth, wave hello.', []), ('The big robot ropemaking pots, wave hello.', []), ('It ropemaking pots, wave hello.', []), ('The red ropemaking pots are red, wave hello.', ['wave()']), ('The ropemaking pots are red, wave hello.', ['wave()']), ('The robot ropemaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or ropemaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or ropemaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or ropemaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or ropemaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, ropemaking the wall.', [])])
def test_ropemaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
