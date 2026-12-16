"""Claycraft instruction must not plan the rest and report success.

No whitelist skill can claycraft, so planning the rest of the instruction
would seal a successful episode for claycrafting that never happened. The
planner must return no plan instead, while negated ("do not claycraft",
"without claycrafting", coordinated "do not grab or claycraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old claycraft bin", "my red claycraft bin", "the freshly claycrafted red block") --
and passive descriptions ("the red block that was claycrafted", "was just
claycrafted", "that got claycrafted", "that is getting claycrafted") plan exactly as
before, and stop still wins. "Do not only claycraft ..." stays an
instruction; "do not ever again claycraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot claycrafts
the pot", "The robot must claycraft the pot"), while the demonstrative form
"Grab that freshly claycrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Claycraft the pot and wave hello.', 'Claycrafting the pot, grab the red block.', 'Grab the red block, then claycraft the pot.', 'He claycrafts the pot, wave hello.', 'Never wave, claycraft the pot and grab the red block.', 'Claycraft the pot, then stand up.'])
def test_claycraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not claycraft the pot, wave hello.', ['wave()']), ('Without claycrafting the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never claycraft the pot, wave hello.', ['wave()']), ('Do not ever claycraft the pot, wave hello.', ['wave()']), ('Cannot claycraft the pot, wave hello.', ['wave()']), ("Shouldn't claycraft the pot, wave hello.", ['wave()']), ('Do not quickly claycraft the pot, wave hello.', ['wave()']), ('Grab the red block near the claycraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red claycraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly claycrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old claycraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red claycraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets claycrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or claycraft the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or claycraft the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_claycraft():
    assert _plan('Stop claycrafting the pot.') == ['stop()']


def test_claycraft_review_controls():
    assert _plan('Do not only claycraft the pot, wave hello.') == []
    assert _plan('Do not ever again claycraft the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now claycrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just claycrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot claycrafts the pot, wave hello.') == []
    assert _plan('The robot must claycraft the pot, wave hello.') == []
    assert _plan('Grab that freshly claycrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or claycraft the wall.', []), ('Do not merely claycraft the wall, wave hello.', []), ('Do not simply claycraft the wall, wave hello.', []), ('Do not solely claycraft the wall, wave hello.', []), ('Grab the red block, neither wave nor claycraft the wall.', ['wave()']), ('Refrain from claycrafting the wall, wave hello.', ['wave()']), ('Avoid claycrafting the wall, wave hello.', ['wave()']), ('Skip claycrafting the wall, wave hello.', ['wave()']), ('The robots in the lab claycraft seams, wave hello.', []), ('The robots that work claycraft seams, wave hello.', []), ('The police claycraft trays, wave hello.', []), ('The alumni claycraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or claycraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Claycrafting is slow, wave hello.', ['wave()']), ('Claycraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots claycraft seams, wave hello.', []), ('The big robots claycraft seams, wave hello.', []), ('The robots quickly claycraft seams, wave hello.', []), ('Do not just claycraft the seam, wave hello.', ['wave()']), ('Do not now claycraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass claycraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children claycraft hides, wave hello.', []), ('The robots do claycraft hides, wave hello.', []), ('Do not grab the block, wave or claycraft the wall, stand up.', []), ('The robots often claycraft seams, wave hello.', []), ('The robots together claycraft seams, wave hello.', []), ('Grab the red block near the claycrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining claycrafted, wave hello.', []), ('Do a claycraft wave.', []), ('Do not grab and claycraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances claycraft the wall, wave hello.', ['wave()']), ('Cl aycraft the wall and wave hello.', []), ('Do not cl aycraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the claycraft on it.', []), ('Grab the red block and apply the claycraft to it.', []), ('Wave hello and pour the claycraft on the block.', []), ('Grab the red block near the claycraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Claycraft is slow, wave hello.', ['wave()']), ('Claycraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab claycraft seams, wave hello.', []), ('The robots that work in the big lab claycraft seams, wave hello.', []), ('Grab the red block claycrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block claycrafted, wave hello.', []), ('Grab the red block that remains claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems claycrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or claycraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or claycraft the wall, stand up.', ['stand_up()']), ('No more claycrafting, wave hello.', ['wave()']), ('Instead of claycrafting, wave hello.', ['wave()']), ('Rather than claycraft the wall, wave hello.', ['wave()']), ('Instead of waving, claycraft the wall.', []), ('Claycraft-free boards are red, wave hello.', ['wave()']), ('Claycrafting the board is slow, wave hello.', ['wave()']), ('Claycrafting seams takes time, wave hello.', ['wave()']), ('Claycrafting the board, grab the red block.', []), ('Cla-ycraft the wall and wave hello.', []), ('Do a claycraft.', []), ('Make a claycraft.', []), ('Perform a claycraft.', []), ('Give it a claycraft.', []), ('Do a claycraft on the seam, wave hello.', []), ('Do a quick claycraft, wave hello.', []), ('Do not do a claycraft, wave hello.', ['wave()']), ('Never give it a claycraft, wave hello.', ['wave()']), ('Grab the claycraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a claycraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot claycraft pots, wave hello.', []), ('The robot claycraft cloth, wave hello.', []), ('The big robot claycraft pots, wave hello.', []), ('It claycraft pots, wave hello.', []), ('The red claycraft pots are red, wave hello.', ['wave()']), ('The claycraft pots are red, wave hello.', ['wave()']), ('The robot claycraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or claycraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or claycraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or claycraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or claycraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, claycraft the wall.', [])])
def test_claycraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
