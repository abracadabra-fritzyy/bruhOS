"""Jacquard instruction must not plan the rest and report success.

No whitelist skill can jacquard, so planning the rest of the instruction
would seal a successful episode for jacquarding that never happened. The
planner must return no plan instead, while negated ("do not jacquard",
"without jacquarding", coordinated "do not grab or jacquard"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old jacquard bin", "my red jacquard bin", "the freshly jacquarded red block") --
and passive descriptions ("the red block that was jacquarded", "was just
jacquarded", "that got jacquarded", "that is getting jacquarded") plan exactly as
before, and stop still wins. "Do not only jacquard ..." stays an
instruction; "do not ever again jacquard ..." does not. The noun
exemption never covers a subject verb phrase ("The robot jacquards
the cloth", "The robot must jacquard the cloth"), while the demonstrative form
"Grab that freshly jacquarded red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Jacquard the cloth and wave hello.', 'Jacquarding the cloth, grab the red block.', 'Grab the red block, then jacquard the cloth.', 'He jacquards the cloth, wave hello.', 'Never wave, jacquard the cloth and grab the red block.', 'Jacquard the cloth, then stand up.'])
def test_jacquard_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not jacquard the cloth, wave hello.', ['wave()']), ('Without jacquarding the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never jacquard the cloth, wave hello.', ['wave()']), ('Do not ever jacquard the cloth, wave hello.', ['wave()']), ('Cannot jacquard the cloth, wave hello.', ['wave()']), ("Shouldn't jacquard the cloth, wave hello.", ['wave()']), ('Do not quickly jacquard the cloth, wave hello.', ['wave()']), ('Grab the red block near the jacquard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red jacquard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly jacquarded red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old jacquard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red jacquard bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets jacquarded every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or jacquard the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or jacquard the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_jacquard():
    assert _plan('Stop jacquarding the cloth.') == ['stop()']


def test_jacquard_review_controls():
    assert _plan('Do not only jacquard the cloth, wave hello.') == []
    assert _plan('Do not ever again jacquard the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now jacquarded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just jacquarded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot jacquards the cloth, wave hello.') == []
    assert _plan('The robot must jacquard the cloth, wave hello.') == []
    assert _plan('Grab that freshly jacquarded red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or jacquard the wall.', []), ('Do not merely jacquard the wall, wave hello.', []), ('Do not simply jacquard the wall, wave hello.', []), ('Do not solely jacquard the wall, wave hello.', []), ('Grab the red block, neither wave nor jacquard the wall.', ['wave()']), ('Refrain from jacquarding the wall, wave hello.', ['wave()']), ('Avoid jacquarding the wall, wave hello.', ['wave()']), ('Skip jacquarding the wall, wave hello.', ['wave()']), ('The robots in the lab jacquard seams, wave hello.', []), ('The robots that work jacquard seams, wave hello.', []), ('The police jacquard trays, wave hello.', []), ('The alumni jacquard trays, wave hello.', []), ('Do not grab the big red block near the blue box or jacquard the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Jacquarding is slow, wave hello.', ['wave()']), ('Jacquard bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots jacquard seams, wave hello.', []), ('The big robots jacquard seams, wave hello.', []), ('The robots quickly jacquard seams, wave hello.', []), ('Do not just jacquard the seam, wave hello.', ['wave()']), ('Do not now jacquard the seam, wave hello.', ['wave()']), ('Grab the red block near the glass jacquard bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children jacquard hides, wave hello.', []), ('The robots do jacquard hides, wave hello.', []), ('Do not grab the block, wave or jacquard the wall, stand up.', []), ('The robots often jacquard seams, wave hello.', []), ('The robots together jacquard seams, wave hello.', []), ('Grab the red block near the jacquards.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining jacquarded, wave hello.', []), ('Do a jacquard wave.', []), ('Do not grab and jacquard the wall, wave hello.', ['wave()']), ('Do not under any circumstances jacquard the wall, wave hello.', ['wave()']), ('Ja cquard the wall and wave hello.', []), ('Do not ja cquard the wall, wave hello.', ['wave()']), ('Grab the red block and use the jacquard on it.', []), ('Grab the red block and apply the jacquard to it.', []), ('Wave hello and pour the jacquard on the block.', []), ('Grab the red block near the jacquard on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Jacquard is slow, wave hello.', ['wave()']), ('Jacquard coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab jacquard seams, wave hello.', []), ('The robots that work in the big lab jacquard seams, wave hello.', []), ('Grab the red block jacquarded yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block jacquarded, wave hello.', []), ('Grab the red block that remains jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems jacquarded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or jacquard the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or jacquard the wall, stand up.', ['stand_up()']), ('No more jacquarding, wave hello.', ['wave()']), ('Instead of jacquarding, wave hello.', ['wave()']), ('Rather than jacquard the wall, wave hello.', ['wave()']), ('Instead of waving, jacquard the wall.', []), ('Jacquard-free boards are red, wave hello.', ['wave()']), ('Jacquarding the board is slow, wave hello.', ['wave()']), ('Jacquarding seams takes time, wave hello.', ['wave()']), ('Jacquarding the board, grab the red block.', []), ('Jac-quard the wall and wave hello.', []), ('Do a jacquard.', []), ('Make a jacquard.', []), ('Perform a jacquard.', []), ('Give it a jacquard.', []), ('Do a jacquard on the seam, wave hello.', []), ('Do a quick jacquard, wave hello.', []), ('Do not do a jacquard, wave hello.', ['wave()']), ('Never give it a jacquard, wave hello.', ['wave()']), ('Grab the jacquard bin.', ['walk_toward(target=box)', 'grab()']), ('Make a jacquard bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot jacquard pots, wave hello.', []), ('The robot jacquard cloth, wave hello.', []), ('The big robot jacquard pots, wave hello.', []), ('It jacquard pots, wave hello.', []), ('The red jacquard pots are red, wave hello.', ['wave()']), ('The jacquard pots are red, wave hello.', ['wave()']), ('The robot jacquard bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or jacquard the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or jacquard the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or jacquard the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or jacquard the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, jacquard the wall.', [])])
def test_jacquard_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
