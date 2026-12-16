"""Wirecraft instruction must not plan the rest and report success.

No whitelist skill can wirecraft, so planning the rest of the instruction
would seal a successful episode for wirecrafting that never happened. The
planner must return no plan instead, while negated ("do not wirecraft",
"without wirecrafting", coordinated "do not grab or wirecraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old wirecraft bin", "my red wirecraft bin", "the freshly wirecrafted red block") --
and passive descriptions ("the red block that was wirecrafted", "was just
wirecrafted", "that got wirecrafted", "that is getting wirecrafted") plan exactly as
before, and stop still wins. "Do not only wirecraft ..." stays an
instruction; "do not ever again wirecraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot wirecrafts
the cage", "The robot must wirecraft the cage"), while the demonstrative form
"Grab that freshly wirecrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Wirecraft the cage and wave hello.', 'Wirecrafting the cage, grab the red block.', 'Grab the red block, then wirecraft the cage.', 'He wirecrafts the cage, wave hello.', 'Never wave, wirecraft the cage and grab the red block.', 'Wirecraft the cage, then stand up.'])
def test_wirecraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not wirecraft the cage, wave hello.', ['wave()']), ('Without wirecrafting the cage, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never wirecraft the cage, wave hello.', ['wave()']), ('Do not ever wirecraft the cage, wave hello.', ['wave()']), ('Cannot wirecraft the cage, wave hello.', ['wave()']), ("Shouldn't wirecraft the cage, wave hello.", ['wave()']), ('Do not quickly wirecraft the cage, wave hello.', ['wave()']), ('Grab the red block near the wirecraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red wirecraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly wirecrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old wirecraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red wirecraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets wirecrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wirecraft the cage, stand up.', ['stand_up()']), ('Do not grab the big red block or wirecraft the cage, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_wirecraft():
    assert _plan('Stop wirecrafting the cage.') == ['stop()']


def test_wirecraft_review_controls():
    assert _plan('Do not only wirecraft the cage, wave hello.') == []
    assert _plan('Do not ever again wirecraft the cage, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now wirecrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just wirecrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot wirecrafts the cage, wave hello.') == []
    assert _plan('The robot must wirecraft the cage, wave hello.') == []
    assert _plan('Grab that freshly wirecrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or wirecraft the wall.', []), ('Do not merely wirecraft the wall, wave hello.', []), ('Do not simply wirecraft the wall, wave hello.', []), ('Do not solely wirecraft the wall, wave hello.', []), ('Grab the red block, neither wave nor wirecraft the wall.', ['wave()']), ('Refrain from wirecrafting the wall, wave hello.', ['wave()']), ('Avoid wirecrafting the wall, wave hello.', ['wave()']), ('Skip wirecrafting the wall, wave hello.', ['wave()']), ('The robots in the lab wirecraft seams, wave hello.', []), ('The robots that work wirecraft seams, wave hello.', []), ('The police wirecraft trays, wave hello.', []), ('The alumni wirecraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or wirecraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Wirecrafting is slow, wave hello.', ['wave()']), ('Wirecraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots wirecraft seams, wave hello.', []), ('The big robots wirecraft seams, wave hello.', []), ('The robots quickly wirecraft seams, wave hello.', []), ('Do not just wirecraft the seam, wave hello.', ['wave()']), ('Do not now wirecraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass wirecraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children wirecraft hides, wave hello.', []), ('The robots do wirecraft hides, wave hello.', []), ('Do not grab the block, wave or wirecraft the wall, stand up.', []), ('The robots often wirecraft seams, wave hello.', []), ('The robots together wirecraft seams, wave hello.', []), ('Grab the red block near the wirecrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining wirecrafted, wave hello.', []), ('Do a wirecraft wave.', []), ('Do not grab and wirecraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances wirecraft the wall, wave hello.', ['wave()']), ('Wi recraft the wall and wave hello.', []), ('Do not wi recraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the wirecraft on it.', []), ('Grab the red block and apply the wirecraft to it.', []), ('Wave hello and pour the wirecraft on the block.', []), ('Grab the red block near the wirecraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Wirecraft is slow, wave hello.', ['wave()']), ('Wirecraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab wirecraft seams, wave hello.', []), ('The robots that work in the big lab wirecraft seams, wave hello.', []), ('Grab the red block wirecrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block wirecrafted, wave hello.', []), ('Grab the red block that remains wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems wirecrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or wirecraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or wirecraft the wall, stand up.', ['stand_up()']), ('No more wirecrafting, wave hello.', ['wave()']), ('Instead of wirecrafting, wave hello.', ['wave()']), ('Rather than wirecraft the wall, wave hello.', ['wave()']), ('Instead of waving, wirecraft the wall.', []), ('Wirecraft-free boards are red, wave hello.', ['wave()']), ('Wirecrafting the board is slow, wave hello.', ['wave()']), ('Wirecrafting seams takes time, wave hello.', ['wave()']), ('Wirecrafting the board, grab the red block.', []), ('Wir-ecraft the wall and wave hello.', []), ('Do a wirecraft.', []), ('Make a wirecraft.', []), ('Perform a wirecraft.', []), ('Give it a wirecraft.', []), ('Do a wirecraft on the seam, wave hello.', []), ('Do a quick wirecraft, wave hello.', []), ('Do not do a wirecraft, wave hello.', ['wave()']), ('Never give it a wirecraft, wave hello.', ['wave()']), ('Grab the wirecraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a wirecraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot wirecraft pots, wave hello.', []), ('The robot wirecraft cloth, wave hello.', []), ('The big robot wirecraft pots, wave hello.', []), ('It wirecraft pots, wave hello.', []), ('The red wirecraft pots are red, wave hello.', ['wave()']), ('The wirecraft pots are red, wave hello.', ['wave()']), ('The robot wirecraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or wirecraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or wirecraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or wirecraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or wirecraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, wirecraft the wall.', [])])
def test_wirecraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
