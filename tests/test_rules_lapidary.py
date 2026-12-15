"""Lapidary instruction must not plan the rest and report success.

No whitelist skill can lapidary, so planning the rest of the instruction
would seal a successful episode for lapidarying that never happened. The
planner must return no plan instead, while negated ("do not lapidary",
"without lapidarying", coordinated "do not grab or lapidary"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lapidary bin", "my red lapidary bin", "the freshly lapidaryed red block") --
and passive descriptions ("the red block that was lapidaryed", "was just
lapidaryed", "that got lapidaryed", "that is getting lapidaryed") plan exactly as
before, and stop still wins. "Do not only lapidary ..." stays an
instruction; "do not ever again lapidary ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lapidarys
the stone", "The robot must lapidary the stone"), while the demonstrative form
"Grab that freshly lapidaryed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lapidary the stone and wave hello.', 'Lapidarying the stone, grab the red block.', 'Grab the red block, then lapidary the stone.', 'He lapidarys the stone, wave hello.', 'Never wave, lapidary the stone and grab the red block.', 'Lapidary the stone, then stand up.'])
def test_lapidary_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lapidary the stone, wave hello.', ['wave()']), ('Without lapidarying the stone, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lapidary the stone, wave hello.', ['wave()']), ('Do not ever lapidary the stone, wave hello.', ['wave()']), ('Cannot lapidary the stone, wave hello.', ['wave()']), ("Shouldn't lapidary the stone, wave hello.", ['wave()']), ('Do not quickly lapidary the stone, wave hello.', ['wave()']), ('Grab the red block near the lapidary bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lapidary bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lapidaryed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lapidary bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lapidary bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lapidaryed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lapidary the stone, stand up.', ['stand_up()']), ('Do not grab the big red block or lapidary the stone, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lapidary():
    assert _plan('Stop lapidarying the stone.') == ['stop()']


def test_lapidary_review_controls():
    assert _plan('Do not only lapidary the stone, wave hello.') == []
    assert _plan('Do not ever again lapidary the stone, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lapidaryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lapidaryed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lapidarys the stone, wave hello.') == []
    assert _plan('The robot must lapidary the stone, wave hello.') == []
    assert _plan('Grab that freshly lapidaryed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lapidary the wall.', []), ('Do not merely lapidary the wall, wave hello.', []), ('Do not simply lapidary the wall, wave hello.', []), ('Do not solely lapidary the wall, wave hello.', []), ('Grab the red block, neither wave nor lapidary the wall.', ['wave()']), ('Refrain from lapidarying the wall, wave hello.', ['wave()']), ('Avoid lapidarying the wall, wave hello.', ['wave()']), ('Skip lapidarying the wall, wave hello.', ['wave()']), ('The robots in the lab lapidary seams, wave hello.', []), ('The robots that work lapidary seams, wave hello.', []), ('The police lapidary trays, wave hello.', []), ('The alumni lapidary trays, wave hello.', []), ('Do not grab the big red block near the blue box or lapidary the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Lapidarying is slow, wave hello.', ['wave()']), ('Lapidary bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lapidary seams, wave hello.', []), ('The big robots lapidary seams, wave hello.', []), ('The robots quickly lapidary seams, wave hello.', []), ('Do not just lapidary the seam, wave hello.', ['wave()']), ('Do not now lapidary the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lapidary bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lapidary hides, wave hello.', []), ('The robots do lapidary hides, wave hello.', []), ('Do not grab the block, wave or lapidary the wall, stand up.', []), ('The robots often lapidary seams, wave hello.', []), ('The robots together lapidary seams, wave hello.', []), ('Grab the red block near the lapidarys.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining lapidaryed, wave hello.', []), ('Do a lapidary wave.', []), ('Do not grab and lapidary the wall, wave hello.', ['wave()']), ('Do not under any circumstances lapidary the wall, wave hello.', ['wave()']), ('La pidary the wall and wave hello.', []), ('Do not la pidary the wall, wave hello.', ['wave()']), ('Grab the red block and use the lapidary on it.', []), ('Grab the red block and apply the lapidary to it.', []), ('Wave hello and pour the lapidary on the block.', []), ('Grab the red block near the lapidary on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Lapidary is slow, wave hello.', ['wave()']), ('Lapidary coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab lapidary seams, wave hello.', []), ('The robots that work in the big lab lapidary seams, wave hello.', []), ('Grab the red block lapidaryed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block lapidaryed, wave hello.', []), ('Grab the red block that remains lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems lapidaryed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or lapidary the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or lapidary the wall, stand up.', ['stand_up()']), ('No more lapidarying, wave hello.', ['wave()']), ('Instead of lapidarying, wave hello.', ['wave()']), ('Rather than lapidary the wall, wave hello.', ['wave()']), ('Instead of waving, lapidary the wall.', []), ('Lapidary-free boards are red, wave hello.', ['wave()']), ('Lapidarying the board is slow, wave hello.', ['wave()']), ('Lapidarying seams takes time, wave hello.', ['wave()']), ('Lapidarying the board, grab the red block.', []), ('Lap-idary the wall and wave hello.', []), ('Do a lapidary.', []), ('Make a lapidary.', []), ('Perform a lapidary.', []), ('Give it a lapidary.', []), ('Do a lapidary on the seam, wave hello.', []), ('Do a quick lapidary, wave hello.', []), ('Do not do a lapidary, wave hello.', ['wave()']), ('Never give it a lapidary, wave hello.', ['wave()']), ('Grab the lapidary bin.', ['walk_toward(target=box)', 'grab()']), ('Make a lapidary bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot lapidary pots, wave hello.', []), ('The robot lapidary cloth, wave hello.', []), ('The big robot lapidary pots, wave hello.', []), ('It lapidary pots, wave hello.', []), ('The red lapidary pots are red, wave hello.', ['wave()']), ('The lapidary pots are red, wave hello.', ['wave()']), ('The robot lapidary bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or lapidary the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or lapidary the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or lapidary the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or lapidary the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, lapidary the wall.', [])])
def test_lapidary_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
