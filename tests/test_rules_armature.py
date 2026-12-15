"""Armature instruction must not plan the rest and report success.

No whitelist skill can armature, so planning the rest of the instruction
would seal a successful episode for armatureing that never happened. The
planner must return no plan instead, while negated ("do not armature",
"without armatureing", coordinated "do not grab or armature"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old armature bin", "my red armature bin", "the freshly armatureed red block") --
and passive descriptions ("the red block that was armatureed", "was just
armatureed", "that got armatureed", "that is getting armatureed") plan exactly as
before, and stop still wins. "Do not only armature ..." stays an
instruction; "do not ever again armature ..." does not. The noun
exemption never covers a subject verb phrase ("The robot armatures
the statue", "The robot must armature the statue"), while the demonstrative form
"Grab that freshly armatureed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Armature the statue and wave hello.', 'Armatureing the statue, grab the red block.', 'Grab the red block, then armature the statue.', 'He armatures the statue, wave hello.', 'Never wave, armature the statue and grab the red block.', 'Armature the statue, then stand up.'])
def test_armature_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not armature the statue, wave hello.', ['wave()']), ('Without armatureing the statue, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never armature the statue, wave hello.', ['wave()']), ('Do not ever armature the statue, wave hello.', ['wave()']), ('Cannot armature the statue, wave hello.', ['wave()']), ("Shouldn't armature the statue, wave hello.", ['wave()']), ('Do not quickly armature the statue, wave hello.', ['wave()']), ('Grab the red block near the armature bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red armature bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly armatureed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old armature bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red armature bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets armatureed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or armature the statue, stand up.', ['stand_up()']), ('Do not grab the big red block or armature the statue, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_armature():
    assert _plan('Stop armatureing the statue.') == ['stop()']


def test_armature_review_controls():
    assert _plan('Do not only armature the statue, wave hello.') == []
    assert _plan('Do not ever again armature the statue, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now armatureed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just armatureed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot armatures the statue, wave hello.') == []
    assert _plan('The robot must armature the statue, wave hello.') == []
    assert _plan('Grab that freshly armatureed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or armature the wall.', []), ('Do not merely armature the wall, wave hello.', []), ('Do not simply armature the wall, wave hello.', []), ('Do not solely armature the wall, wave hello.', []), ('Grab the red block, neither wave nor armature the wall.', ['wave()']), ('Refrain from armatureing the wall, wave hello.', ['wave()']), ('Avoid armatureing the wall, wave hello.', ['wave()']), ('Skip armatureing the wall, wave hello.', ['wave()']), ('The robots in the lab armature seams, wave hello.', []), ('The robots that work armature seams, wave hello.', []), ('The police armature trays, wave hello.', []), ('The alumni armature trays, wave hello.', []), ('Do not grab the big red block near the blue box or armature the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Armatureing is slow, wave hello.', ['wave()']), ('Armature bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots armature seams, wave hello.', []), ('The big robots armature seams, wave hello.', []), ('The robots quickly armature seams, wave hello.', []), ('Do not just armature the seam, wave hello.', ['wave()']), ('Do not now armature the seam, wave hello.', ['wave()']), ('Grab the red block near the glass armature bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children armature hides, wave hello.', []), ('The robots do armature hides, wave hello.', []), ('Do not grab the block, wave or armature the wall, stand up.', []), ('The robots often armature seams, wave hello.', []), ('The robots together armature seams, wave hello.', []), ('Grab the red block near the armatures.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining armatureed, wave hello.', []), ('Do a armature wave.', []), ('Do not grab and armature the wall, wave hello.', ['wave()']), ('Do not under any circumstances armature the wall, wave hello.', ['wave()']), ('Ar mature the wall and wave hello.', []), ('Do not ar mature the wall, wave hello.', ['wave()']), ('Grab the red block and use the armature on it.', []), ('Grab the red block and apply the armature to it.', []), ('Wave hello and pour the armature on the block.', []), ('Grab the red block near the armature on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Armature is slow, wave hello.', ['wave()']), ('Armature coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab armature seams, wave hello.', []), ('The robots that work in the big lab armature seams, wave hello.', []), ('Grab the red block armatureed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block armatureed, wave hello.', []), ('Grab the red block that remains armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems armatureed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or armature the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or armature the wall, stand up.', ['stand_up()']), ('No more armatureing, wave hello.', ['wave()']), ('Instead of armatureing, wave hello.', ['wave()']), ('Rather than armature the wall, wave hello.', ['wave()']), ('Instead of waving, armature the wall.', []), ('Armature-free boards are red, wave hello.', ['wave()']), ('Armatureing the board is slow, wave hello.', ['wave()']), ('Armatureing seams takes time, wave hello.', ['wave()']), ('Armatureing the board, grab the red block.', []), ('Arm-ature the wall and wave hello.', []), ('Do a armature.', []), ('Make a armature.', []), ('Perform a armature.', []), ('Give it a armature.', []), ('Do a armature on the seam, wave hello.', []), ('Do a quick armature, wave hello.', []), ('Do not do a armature, wave hello.', ['wave()']), ('Never give it a armature, wave hello.', ['wave()']), ('Grab the armature bin.', ['walk_toward(target=box)', 'grab()']), ('Make a armature bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot armature pots, wave hello.', []), ('The robot armature cloth, wave hello.', []), ('The big robot armature pots, wave hello.', []), ('It armature pots, wave hello.', []), ('The red armature pots are red, wave hello.', ['wave()']), ('The armature pots are red, wave hello.', ['wave()']), ('The robot armature bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or armature the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or armature the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or armature the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or armature the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, armature the wall.', [])])
def test_armature_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
