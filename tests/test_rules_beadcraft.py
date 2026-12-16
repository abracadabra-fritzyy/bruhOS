"""Beadcraft instruction must not plan the rest and report success.

No whitelist skill can beadcraft, so planning the rest of the instruction
would seal a successful episode for beadcrafting that never happened. The
planner must return no plan instead, while negated ("do not beadcraft",
"without beadcrafting", coordinated "do not grab or beadcraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old beadcraft bin", "my red beadcraft bin", "the freshly beadcrafted red block") --
and passive descriptions ("the red block that was beadcrafted", "was just
beadcrafted", "that got beadcrafted", "that is getting beadcrafted") plan exactly as
before, and stop still wins. "Do not only beadcraft ..." stays an
instruction; "do not ever again beadcraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot beadcrafts
the necklace", "The robot must beadcraft the necklace"), while the demonstrative form
"Grab that freshly beadcrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Beadcraft the necklace and wave hello.', 'Beadcrafting the necklace, grab the red block.', 'Grab the red block, then beadcraft the necklace.', 'He beadcrafts the necklace, wave hello.', 'Never wave, beadcraft the necklace and grab the red block.', 'Beadcraft the necklace, then stand up.'])
def test_beadcraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not beadcraft the necklace, wave hello.', ['wave()']), ('Without beadcrafting the necklace, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never beadcraft the necklace, wave hello.', ['wave()']), ('Do not ever beadcraft the necklace, wave hello.', ['wave()']), ('Cannot beadcraft the necklace, wave hello.', ['wave()']), ("Shouldn't beadcraft the necklace, wave hello.", ['wave()']), ('Do not quickly beadcraft the necklace, wave hello.', ['wave()']), ('Grab the red block near the beadcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red beadcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly beadcrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old beadcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red beadcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets beadcrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or beadcraft the necklace, stand up.', ['stand_up()']), ('Do not grab the big red block or beadcraft the necklace, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_beadcraft():
    assert _plan('Stop beadcrafting the necklace.') == ['stop()']


def test_beadcraft_review_controls():
    assert _plan('Do not only beadcraft the necklace, wave hello.') == []
    assert _plan('Do not ever again beadcraft the necklace, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now beadcrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just beadcrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot beadcrafts the necklace, wave hello.') == []
    assert _plan('The robot must beadcraft the necklace, wave hello.') == []
    assert _plan('Grab that freshly beadcrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or beadcraft the wall.', []), ('Do not merely beadcraft the wall, wave hello.', []), ('Do not simply beadcraft the wall, wave hello.', []), ('Do not solely beadcraft the wall, wave hello.', []), ('Grab the red block, neither wave nor beadcraft the wall.', ['wave()']), ('Refrain from beadcrafting the wall, wave hello.', ['wave()']), ('Avoid beadcrafting the wall, wave hello.', ['wave()']), ('Skip beadcrafting the wall, wave hello.', ['wave()']), ('The robots in the lab beadcraft seams, wave hello.', []), ('The robots that work beadcraft seams, wave hello.', []), ('The police beadcraft trays, wave hello.', []), ('The alumni beadcraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or beadcraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Beadcrafting is slow, wave hello.', ['wave()']), ('Beadcraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots beadcraft seams, wave hello.', []), ('The big robots beadcraft seams, wave hello.', []), ('The robots quickly beadcraft seams, wave hello.', []), ('Do not just beadcraft the seam, wave hello.', ['wave()']), ('Do not now beadcraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass beadcraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children beadcraft hides, wave hello.', []), ('The robots do beadcraft hides, wave hello.', []), ('Do not grab the block, wave or beadcraft the wall, stand up.', []), ('The robots often beadcraft seams, wave hello.', []), ('The robots together beadcraft seams, wave hello.', []), ('Grab the red block near the beadcrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining beadcrafted, wave hello.', []), ('Do a beadcraft wave.', []), ('Do not grab and beadcraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances beadcraft the wall, wave hello.', ['wave()']), ('Be adcraft the wall and wave hello.', []), ('Do not be adcraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the beadcraft on it.', []), ('Grab the red block and apply the beadcraft to it.', []), ('Wave hello and pour the beadcraft on the block.', []), ('Grab the red block near the beadcraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Beadcraft is slow, wave hello.', ['wave()']), ('Beadcraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab beadcraft seams, wave hello.', []), ('The robots that work in the big lab beadcraft seams, wave hello.', []), ('Grab the red block beadcrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block beadcrafted, wave hello.', []), ('Grab the red block that remains beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems beadcrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or beadcraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or beadcraft the wall, stand up.', ['stand_up()']), ('No more beadcrafting, wave hello.', ['wave()']), ('Instead of beadcrafting, wave hello.', ['wave()']), ('Rather than beadcraft the wall, wave hello.', ['wave()']), ('Instead of waving, beadcraft the wall.', []), ('Beadcraft-free boards are red, wave hello.', ['wave()']), ('Beadcrafting the board is slow, wave hello.', ['wave()']), ('Beadcrafting seams takes time, wave hello.', ['wave()']), ('Beadcrafting the board, grab the red block.', []), ('Bea-dcraft the wall and wave hello.', []), ('Do a beadcraft.', []), ('Make a beadcraft.', []), ('Perform a beadcraft.', []), ('Give it a beadcraft.', []), ('Do a beadcraft on the seam, wave hello.', []), ('Do a quick beadcraft, wave hello.', []), ('Do not do a beadcraft, wave hello.', ['wave()']), ('Never give it a beadcraft, wave hello.', ['wave()']), ('Grab the beadcraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a beadcraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot beadcraft pots, wave hello.', []), ('The robot beadcraft cloth, wave hello.', []), ('The big robot beadcraft pots, wave hello.', []), ('It beadcraft pots, wave hello.', []), ('The red beadcraft pots are red, wave hello.', ['wave()']), ('The beadcraft pots are red, wave hello.', ['wave()']), ('The robot beadcraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or beadcraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or beadcraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or beadcraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or beadcraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, beadcraft the wall.', [])])
def test_beadcraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
