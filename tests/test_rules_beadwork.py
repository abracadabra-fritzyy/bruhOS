"""Beadwork instruction must not plan the rest and report success.

No whitelist skill can beadwork, so planning the rest of the instruction
would seal a successful episode for beadworking that never happened. The
planner must return no plan instead, while negated ("do not beadwork",
"without beadworking", coordinated "do not grab or beadwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old beadwork bin", "my red beadwork bin", "the freshly beadworked red block") --
and passive descriptions ("the red block that was beadworked", "was just
beadworked", "that got beadworked", "that is getting beadworked") plan exactly as
before, and stop still wins. "Do not only beadwork ..." stays an
instruction; "do not ever again beadwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot beadworks
the collar", "The robot must beadwork the collar"), while the demonstrative form
"Grab that freshly beadworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Beadwork the collar and wave hello.', 'Beadworking the collar, grab the red block.', 'Grab the red block, then beadwork the collar.', 'He beadworks the collar, wave hello.', 'Never wave, beadwork the collar and grab the red block.', 'Beadwork the collar, then stand up.'])
def test_beadwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not beadwork the collar, wave hello.', ['wave()']), ('Without beadworking the collar, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never beadwork the collar, wave hello.', ['wave()']), ('Do not ever beadwork the collar, wave hello.', ['wave()']), ('Cannot beadwork the collar, wave hello.', ['wave()']), ("Shouldn't beadwork the collar, wave hello.", ['wave()']), ('Do not quickly beadwork the collar, wave hello.', ['wave()']), ('Grab the red block near the beadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red beadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly beadworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old beadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red beadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets beadworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or beadwork the collar, stand up.', ['stand_up()']), ('Do not grab the big red block or beadwork the collar, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_beadwork():
    assert _plan('Stop beadworking the collar.') == ['stop()']


def test_beadwork_review_controls():
    assert _plan('Do not only beadwork the collar, wave hello.') == []
    assert _plan('Do not ever again beadwork the collar, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now beadworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just beadworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot beadworks the collar, wave hello.') == []
    assert _plan('The robot must beadwork the collar, wave hello.') == []
    assert _plan('Grab that freshly beadworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or beadwork the wall.', []), ('Do not merely beadwork the wall, wave hello.', []), ('Do not simply beadwork the wall, wave hello.', []), ('Do not solely beadwork the wall, wave hello.', []), ('Grab the red block, neither wave nor beadwork the wall.', ['wave()']), ('Refrain from beadworking the wall, wave hello.', ['wave()']), ('Avoid beadworking the wall, wave hello.', ['wave()']), ('Skip beadworking the wall, wave hello.', ['wave()']), ('The robots in the lab beadwork seams, wave hello.', []), ('The robots that work beadwork seams, wave hello.', []), ('The police beadwork trays, wave hello.', []), ('The alumni beadwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or beadwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Beadworking is slow, wave hello.', ['wave()']), ('Beadwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots beadwork seams, wave hello.', []), ('The big robots beadwork seams, wave hello.', []), ('The robots quickly beadwork seams, wave hello.', []), ('Do not just beadwork the seam, wave hello.', ['wave()']), ('Do not now beadwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass beadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children beadwork hides, wave hello.', []), ('The robots do beadwork hides, wave hello.', []), ('Do not grab the block, wave or beadwork the wall, stand up.', []), ('The robots often beadwork seams, wave hello.', []), ('The robots together beadwork seams, wave hello.', []), ('Grab the red block near the beadworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining beadworked, wave hello.', []), ('Do a beadwork wave.', []), ('Do not grab and beadwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances beadwork the wall, wave hello.', ['wave()']), ('Be adwork the wall and wave hello.', []), ('Do not be adwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the beadwork on it.', []), ('Grab the red block and apply the beadwork to it.', []), ('Wave hello and pour the beadwork on the block.', []), ('Grab the red block near the beadwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Beadwork is slow, wave hello.', ['wave()']), ('Beadwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab beadwork seams, wave hello.', []), ('The robots that work in the big lab beadwork seams, wave hello.', []), ('Grab the red block beadworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block beadworked, wave hello.', []), ('Grab the red block that remains beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems beadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or beadwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or beadwork the wall, stand up.', ['stand_up()']), ('No more beadworking, wave hello.', ['wave()']), ('Instead of beadworking, wave hello.', ['wave()']), ('Rather than beadwork the wall, wave hello.', ['wave()']), ('Instead of waving, beadwork the wall.', []), ('Beadwork-free boards are red, wave hello.', ['wave()']), ('Beadworking the board is slow, wave hello.', ['wave()']), ('Beadworking seams takes time, wave hello.', ['wave()']), ('Beadworking the board, grab the red block.', []), ('Bea-dwork the wall and wave hello.', []), ('Do a beadwork.', []), ('Make a beadwork.', []), ('Perform a beadwork.', []), ('Give it a beadwork.', []), ('Do a beadwork on the seam, wave hello.', []), ('Do a quick beadwork, wave hello.', []), ('Do not do a beadwork, wave hello.', ['wave()']), ('Never give it a beadwork, wave hello.', ['wave()']), ('Grab the beadwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a beadwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot beadwork pots, wave hello.', []), ('The robot beadwork cloth, wave hello.', []), ('The big robot beadwork pots, wave hello.', []), ('It beadwork pots, wave hello.', []), ('The red beadwork pots are red, wave hello.', ['wave()']), ('The beadwork pots are red, wave hello.', ['wave()']), ('The robot beadwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or beadwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or beadwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or beadwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or beadwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, beadwork the wall.', [])])
def test_beadwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
