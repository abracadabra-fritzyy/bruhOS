"""Dollmaking instruction must not plan the rest and report success.

No whitelist skill can dollmaking, so planning the rest of the instruction
would seal a successful episode for dollmakinging that never happened. The
planner must return no plan instead, while negated ("do not dollmaking",
"without dollmakinging", coordinated "do not grab or dollmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old dollmaking bin", "my red dollmaking bin", "the freshly dollmakinged red block") --
and passive descriptions ("the red block that was dollmakinged", "was just
dollmakinged", "that got dollmakinged", "that is getting dollmakinged") plan exactly as
before, and stop still wins. "Do not only dollmaking ..." stays an
instruction; "do not ever again dollmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot dollmakings
the puppet", "The robot must dollmaking the puppet"), while the demonstrative form
"Grab that freshly dollmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Dollmaking the puppet and wave hello.', 'Dollmakinging the puppet, grab the red block.', 'Grab the red block, then dollmaking the puppet.', 'He dollmakings the puppet, wave hello.', 'Never wave, dollmaking the puppet and grab the red block.', 'Dollmaking the puppet, then stand up.'])
def test_dollmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not dollmaking the puppet, wave hello.', ['wave()']), ('Without dollmakinging the puppet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never dollmaking the puppet, wave hello.', ['wave()']), ('Do not ever dollmaking the puppet, wave hello.', ['wave()']), ('Cannot dollmaking the puppet, wave hello.', ['wave()']), ("Shouldn't dollmaking the puppet, wave hello.", ['wave()']), ('Do not quickly dollmaking the puppet, wave hello.', ['wave()']), ('Grab the red block near the dollmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red dollmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly dollmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old dollmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red dollmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets dollmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or dollmaking the puppet, stand up.', ['stand_up()']), ('Do not grab the big red block or dollmaking the puppet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_dollmaking():
    assert _plan('Stop dollmakinging the puppet.') == ['stop()']


def test_dollmaking_review_controls():
    assert _plan('Do not only dollmaking the puppet, wave hello.') == []
    assert _plan('Do not ever again dollmaking the puppet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now dollmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just dollmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot dollmakings the puppet, wave hello.') == []
    assert _plan('The robot must dollmaking the puppet, wave hello.') == []
    assert _plan('Grab that freshly dollmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or dollmaking the wall.', []), ('Do not merely dollmaking the wall, wave hello.', []), ('Do not simply dollmaking the wall, wave hello.', []), ('Do not solely dollmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor dollmaking the wall.', ['wave()']), ('Refrain from dollmakinging the wall, wave hello.', ['wave()']), ('Avoid dollmakinging the wall, wave hello.', ['wave()']), ('Skip dollmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab dollmaking seams, wave hello.', []), ('The robots that work dollmaking seams, wave hello.', []), ('The police dollmaking trays, wave hello.', []), ('The alumni dollmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or dollmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Dollmakinging is slow, wave hello.', ['wave()']), ('Dollmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots dollmaking seams, wave hello.', []), ('The big robots dollmaking seams, wave hello.', []), ('The robots quickly dollmaking seams, wave hello.', []), ('Do not just dollmaking the seam, wave hello.', ['wave()']), ('Do not now dollmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass dollmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children dollmaking hides, wave hello.', []), ('The robots do dollmaking hides, wave hello.', []), ('Do not grab the block, wave or dollmaking the wall, stand up.', []), ('The robots often dollmaking seams, wave hello.', []), ('The robots together dollmaking seams, wave hello.', []), ('Grab the red block near the dollmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining dollmakinged, wave hello.', []), ('Do a dollmaking wave.', []), ('Do not grab and dollmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances dollmaking the wall, wave hello.', ['wave()']), ('Do llmaking the wall and wave hello.', []), ('Do not do llmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the dollmaking on it.', []), ('Grab the red block and apply the dollmaking to it.', []), ('Wave hello and pour the dollmaking on the block.', []), ('Grab the red block near the dollmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Dollmaking is slow, wave hello.', ['wave()']), ('Dollmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab dollmaking seams, wave hello.', []), ('The robots that work in the big lab dollmaking seams, wave hello.', []), ('Grab the red block dollmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block dollmakinged, wave hello.', []), ('Grab the red block that remains dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems dollmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or dollmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or dollmaking the wall, stand up.', ['stand_up()']), ('No more dollmakinging, wave hello.', ['wave()']), ('Instead of dollmakinging, wave hello.', ['wave()']), ('Rather than dollmaking the wall, wave hello.', ['wave()']), ('Instead of waving, dollmaking the wall.', []), ('Dollmaking-free boards are red, wave hello.', ['wave()']), ('Dollmakinging the board is slow, wave hello.', ['wave()']), ('Dollmakinging seams takes time, wave hello.', ['wave()']), ('Dollmakinging the board, grab the red block.', []), ('Dol-lmaking the wall and wave hello.', []), ('Do a dollmaking.', []), ('Make a dollmaking.', []), ('Perform a dollmaking.', []), ('Give it a dollmaking.', []), ('Do a dollmaking on the seam, wave hello.', []), ('Do a quick dollmaking, wave hello.', []), ('Do not do a dollmaking, wave hello.', ['wave()']), ('Never give it a dollmaking, wave hello.', ['wave()']), ('Grab the dollmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a dollmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot dollmaking pots, wave hello.', []), ('The robot dollmaking cloth, wave hello.', []), ('The big robot dollmaking pots, wave hello.', []), ('It dollmaking pots, wave hello.', []), ('The red dollmaking pots are red, wave hello.', ['wave()']), ('The dollmaking pots are red, wave hello.', ['wave()']), ('The robot dollmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or dollmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or dollmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or dollmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or dollmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, dollmaking the wall.', [])])
def test_dollmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
