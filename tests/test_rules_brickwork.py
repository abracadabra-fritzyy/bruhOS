"""Brickwork instruction must not plan the rest and report success.

No whitelist skill can brickwork, so planning the rest of the instruction
would seal a successful episode for brickworking that never happened. The
planner must return no plan instead, while negated ("do not brickwork",
"without brickworking", coordinated "do not grab or brickwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old brickwork bin", "my red brickwork bin", "the freshly brickworked red block") --
and passive descriptions ("the red block that was brickworked", "was just
brickworked", "that got brickworked", "that is getting brickworked") plan exactly as
before, and stop still wins. "Do not only brickwork ..." stays an
instruction; "do not ever again brickwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot brickworks
the wall", "The robot must brickwork the wall"), while the demonstrative form
"Grab that freshly brickworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Brickwork the wall and wave hello.', 'Brickworking the wall, grab the red block.', 'Grab the red block, then brickwork the wall.', 'He brickworks the wall, wave hello.', 'Never wave, brickwork the wall and grab the red block.', 'Brickwork the wall, then stand up.'])
def test_brickwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not brickwork the wall, wave hello.', ['wave()']), ('Without brickworking the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never brickwork the wall, wave hello.', ['wave()']), ('Do not ever brickwork the wall, wave hello.', ['wave()']), ('Cannot brickwork the wall, wave hello.', ['wave()']), ("Shouldn't brickwork the wall, wave hello.", ['wave()']), ('Do not quickly brickwork the wall, wave hello.', ['wave()']), ('Grab the red block near the brickwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red brickwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly brickworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old brickwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red brickwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets brickworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or brickwork the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_brickwork():
    assert _plan('Stop brickworking the wall.') == ['stop()']


def test_brickwork_review_controls():
    assert _plan('Do not only brickwork the wall, wave hello.') == []
    assert _plan('Do not ever again brickwork the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now brickworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just brickworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot brickworks the wall, wave hello.') == []
    assert _plan('The robot must brickwork the wall, wave hello.') == []
    assert _plan('Grab that freshly brickworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or brickwork the wall.', []), ('Do not merely brickwork the wall, wave hello.', []), ('Do not simply brickwork the wall, wave hello.', []), ('Do not solely brickwork the wall, wave hello.', []), ('Grab the red block, neither wave nor brickwork the wall.', ['wave()']), ('Refrain from brickworking the wall, wave hello.', ['wave()']), ('Avoid brickworking the wall, wave hello.', ['wave()']), ('Skip brickworking the wall, wave hello.', ['wave()']), ('The robots in the lab brickwork seams, wave hello.', []), ('The robots that work brickwork seams, wave hello.', []), ('The police brickwork trays, wave hello.', []), ('The alumni brickwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or brickwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Brickworking is slow, wave hello.', ['wave()']), ('Brickwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots brickwork seams, wave hello.', []), ('The big robots brickwork seams, wave hello.', []), ('The robots quickly brickwork seams, wave hello.', []), ('Do not just brickwork the seam, wave hello.', ['wave()']), ('Do not now brickwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass brickwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children brickwork hides, wave hello.', []), ('The robots do brickwork hides, wave hello.', []), ('Do not grab the block, wave or brickwork the wall, stand up.', []), ('The robots often brickwork seams, wave hello.', []), ('The robots together brickwork seams, wave hello.', []), ('Grab the red block near the brickworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining brickworked, wave hello.', []), ('Do a brickwork wave.', []), ('Do not grab and brickwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances brickwork the wall, wave hello.', ['wave()']), ('Br ickwork the wall and wave hello.', []), ('Do not br ickwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the brickwork on it.', []), ('Grab the red block and apply the brickwork to it.', []), ('Wave hello and pour the brickwork on the block.', []), ('Grab the red block near the brickwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Brickwork is slow, wave hello.', ['wave()']), ('Brickwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab brickwork seams, wave hello.', []), ('The robots that work in the big lab brickwork seams, wave hello.', []), ('Grab the red block brickworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block brickworked, wave hello.', []), ('Grab the red block that remains brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems brickworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or brickwork the wall, stand up.', ['stand_up()']), ('No more brickworking, wave hello.', ['wave()']), ('Instead of brickworking, wave hello.', ['wave()']), ('Rather than brickwork the wall, wave hello.', ['wave()']), ('Instead of waving, brickwork the wall.', []), ('Brickwork-free boards are red, wave hello.', ['wave()']), ('Brickworking the board is slow, wave hello.', ['wave()']), ('Brickworking seams takes time, wave hello.', ['wave()']), ('Brickworking the board, grab the red block.', []), ('Bri-ckwork the wall and wave hello.', []), ('Do a brickwork.', []), ('Make a brickwork.', []), ('Perform a brickwork.', []), ('Give it a brickwork.', []), ('Do a brickwork on the seam, wave hello.', []), ('Do a quick brickwork, wave hello.', []), ('Do not do a brickwork, wave hello.', ['wave()']), ('Never give it a brickwork, wave hello.', ['wave()']), ('Grab the brickwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a brickwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot brickwork pots, wave hello.', []), ('The robot brickwork cloth, wave hello.', []), ('The big robot brickwork pots, wave hello.', []), ('It brickwork pots, wave hello.', []), ('The red brickwork pots are red, wave hello.', ['wave()']), ('The brickwork pots are red, wave hello.', ['wave()']), ('The robot brickwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or brickwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, brickwork the wall.', [])])
def test_brickwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
