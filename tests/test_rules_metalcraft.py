"""Metalcraft instruction must not plan the rest and report success.

No whitelist skill can metalcraft, so planning the rest of the instruction
would seal a successful episode for metalcrafting that never happened. The
planner must return no plan instead, while negated ("do not metalcraft",
"without metalcrafting", coordinated "do not grab or metalcraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old metalcraft bin", "my red metalcraft bin", "the freshly metalcrafted red block") --
and passive descriptions ("the red block that was metalcrafted", "was just
metalcrafted", "that got metalcrafted", "that is getting metalcrafted") plan exactly as
before, and stop still wins. "Do not only metalcraft ..." stays an
instruction; "do not ever again metalcraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot metalcrafts
the gate", "The robot must metalcraft the gate"), while the demonstrative form
"Grab that freshly metalcrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Metalcraft the gate and wave hello.', 'Metalcrafting the gate, grab the red block.', 'Grab the red block, then metalcraft the gate.', 'He metalcrafts the gate, wave hello.', 'Never wave, metalcraft the gate and grab the red block.', 'Metalcraft the gate, then stand up.'])
def test_metalcraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not metalcraft the gate, wave hello.', ['wave()']), ('Without metalcrafting the gate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never metalcraft the gate, wave hello.', ['wave()']), ('Do not ever metalcraft the gate, wave hello.', ['wave()']), ('Cannot metalcraft the gate, wave hello.', ['wave()']), ("Shouldn't metalcraft the gate, wave hello.", ['wave()']), ('Do not quickly metalcraft the gate, wave hello.', ['wave()']), ('Grab the red block near the metalcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red metalcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly metalcrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old metalcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red metalcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets metalcrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or metalcraft the gate, stand up.', ['stand_up()']), ('Do not grab the big red block or metalcraft the gate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_metalcraft():
    assert _plan('Stop metalcrafting the gate.') == ['stop()']


def test_metalcraft_review_controls():
    assert _plan('Do not only metalcraft the gate, wave hello.') == []
    assert _plan('Do not ever again metalcraft the gate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now metalcrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just metalcrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot metalcrafts the gate, wave hello.') == []
    assert _plan('The robot must metalcraft the gate, wave hello.') == []
    assert _plan('Grab that freshly metalcrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or metalcraft the wall.', []), ('Do not merely metalcraft the wall, wave hello.', []), ('Do not simply metalcraft the wall, wave hello.', []), ('Do not solely metalcraft the wall, wave hello.', []), ('Grab the red block, neither wave nor metalcraft the wall.', ['wave()']), ('Refrain from metalcrafting the wall, wave hello.', ['wave()']), ('Avoid metalcrafting the wall, wave hello.', ['wave()']), ('Skip metalcrafting the wall, wave hello.', ['wave()']), ('The robots in the lab metalcraft seams, wave hello.', []), ('The robots that work metalcraft seams, wave hello.', []), ('The police metalcraft trays, wave hello.', []), ('The alumni metalcraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or metalcraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Metalcrafting is slow, wave hello.', ['wave()']), ('Metalcraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots metalcraft seams, wave hello.', []), ('The big robots metalcraft seams, wave hello.', []), ('The robots quickly metalcraft seams, wave hello.', []), ('Do not just metalcraft the seam, wave hello.', ['wave()']), ('Do not now metalcraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass metalcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children metalcraft hides, wave hello.', []), ('The robots do metalcraft hides, wave hello.', []), ('Do not grab the block, wave or metalcraft the wall, stand up.', []), ('The robots often metalcraft seams, wave hello.', []), ('The robots together metalcraft seams, wave hello.', []), ('Grab the red block near the metalcrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining metalcrafted, wave hello.', []), ('Do a metalcraft wave.', []), ('Do not grab and metalcraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances metalcraft the wall, wave hello.', ['wave()']), ('Me talcraft the wall and wave hello.', []), ('Do not me talcraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the metalcraft on it.', []), ('Grab the red block and apply the metalcraft to it.', []), ('Wave hello and pour the metalcraft on the block.', []), ('Grab the red block near the metalcraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Metalcraft is slow, wave hello.', ['wave()']), ('Metalcraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab metalcraft seams, wave hello.', []), ('The robots that work in the big lab metalcraft seams, wave hello.', []), ('Grab the red block metalcrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block metalcrafted, wave hello.', []), ('Grab the red block that remains metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems metalcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or metalcraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or metalcraft the wall, stand up.', ['stand_up()']), ('No more metalcrafting, wave hello.', ['wave()']), ('Instead of metalcrafting, wave hello.', ['wave()']), ('Rather than metalcraft the wall, wave hello.', ['wave()']), ('Instead of waving, metalcraft the wall.', []), ('Metalcraft-free boards are red, wave hello.', ['wave()']), ('Metalcrafting the board is slow, wave hello.', ['wave()']), ('Metalcrafting seams takes time, wave hello.', ['wave()']), ('Metalcrafting the board, grab the red block.', []), ('Met-alcraft the wall and wave hello.', []), ('Do a metalcraft.', []), ('Make a metalcraft.', []), ('Perform a metalcraft.', []), ('Give it a metalcraft.', []), ('Do a metalcraft on the seam, wave hello.', []), ('Do a quick metalcraft, wave hello.', []), ('Do not do a metalcraft, wave hello.', ['wave()']), ('Never give it a metalcraft, wave hello.', ['wave()']), ('Grab the metalcraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a metalcraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot metalcraft pots, wave hello.', []), ('The robot metalcraft cloth, wave hello.', []), ('The big robot metalcraft pots, wave hello.', []), ('It metalcraft pots, wave hello.', []), ('The red metalcraft pots are red, wave hello.', ['wave()']), ('The metalcraft pots are red, wave hello.', ['wave()']), ('The robot metalcraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or metalcraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or metalcraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or metalcraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or metalcraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, metalcraft the wall.', [])])
def test_metalcraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
