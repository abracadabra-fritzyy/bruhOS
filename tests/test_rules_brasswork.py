"""Brasswork instruction must not plan the rest and report success.

No whitelist skill can brasswork, so planning the rest of the instruction
would seal a successful episode for brassworking that never happened. The
planner must return no plan instead, while negated ("do not brasswork",
"without brassworking", coordinated "do not grab or brasswork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old brasswork bin", "my red brasswork bin", "the freshly brassworked red block") --
and passive descriptions ("the red block that was brassworked", "was just
brassworked", "that got brassworked", "that is getting brassworked") plan exactly as
before, and stop still wins. "Do not only brasswork ..." stays an
instruction; "do not ever again brasswork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot brassworks
the lamp", "The robot must brasswork the lamp"), while the demonstrative form
"Grab that freshly brassworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Brasswork the lamp and wave hello.', 'Brassworking the lamp, grab the red block.', 'Grab the red block, then brasswork the lamp.', 'He brassworks the lamp, wave hello.', 'Never wave, brasswork the lamp and grab the red block.', 'Brasswork the lamp, then stand up.'])
def test_brasswork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not brasswork the lamp, wave hello.', ['wave()']), ('Without brassworking the lamp, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never brasswork the lamp, wave hello.', ['wave()']), ('Do not ever brasswork the lamp, wave hello.', ['wave()']), ('Cannot brasswork the lamp, wave hello.', ['wave()']), ("Shouldn't brasswork the lamp, wave hello.", ['wave()']), ('Do not quickly brasswork the lamp, wave hello.', ['wave()']), ('Grab the red block near the brasswork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red brasswork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly brassworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old brasswork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red brasswork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets brassworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or brasswork the lamp, stand up.', ['stand_up()']), ('Do not grab the big red block or brasswork the lamp, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_brasswork():
    assert _plan('Stop brassworking the lamp.') == ['stop()']


def test_brasswork_review_controls():
    assert _plan('Do not only brasswork the lamp, wave hello.') == []
    assert _plan('Do not ever again brasswork the lamp, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now brassworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just brassworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot brassworks the lamp, wave hello.') == []
    assert _plan('The robot must brasswork the lamp, wave hello.') == []
    assert _plan('Grab that freshly brassworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or brasswork the wall.', []), ('Do not merely brasswork the wall, wave hello.', []), ('Do not simply brasswork the wall, wave hello.', []), ('Do not solely brasswork the wall, wave hello.', []), ('Grab the red block, neither wave nor brasswork the wall.', ['wave()']), ('Refrain from brassworking the wall, wave hello.', ['wave()']), ('Avoid brassworking the wall, wave hello.', ['wave()']), ('Skip brassworking the wall, wave hello.', ['wave()']), ('The robots in the lab brasswork seams, wave hello.', []), ('The robots that work brasswork seams, wave hello.', []), ('The police brasswork trays, wave hello.', []), ('The alumni brasswork trays, wave hello.', []), ('Do not grab the big red block near the blue box or brasswork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Brassworking is slow, wave hello.', ['wave()']), ('Brasswork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots brasswork seams, wave hello.', []), ('The big robots brasswork seams, wave hello.', []), ('The robots quickly brasswork seams, wave hello.', []), ('Do not just brasswork the seam, wave hello.', ['wave()']), ('Do not now brasswork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass brasswork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children brasswork hides, wave hello.', []), ('The robots do brasswork hides, wave hello.', []), ('Do not grab the block, wave or brasswork the wall, stand up.', []), ('The robots often brasswork seams, wave hello.', []), ('The robots together brasswork seams, wave hello.', []), ('Grab the red block near the brassworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining brassworked, wave hello.', []), ('Do a brasswork wave.', []), ('Do not grab and brasswork the wall, wave hello.', ['wave()']), ('Do not under any circumstances brasswork the wall, wave hello.', ['wave()']), ('Br asswork the wall and wave hello.', []), ('Do not br asswork the wall, wave hello.', ['wave()']), ('Grab the red block and use the brasswork on it.', []), ('Grab the red block and apply the brasswork to it.', []), ('Wave hello and pour the brasswork on the block.', []), ('Grab the red block near the brasswork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Brasswork is slow, wave hello.', ['wave()']), ('Brasswork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab brasswork seams, wave hello.', []), ('The robots that work in the big lab brasswork seams, wave hello.', []), ('Grab the red block brassworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block brassworked, wave hello.', []), ('Grab the red block that remains brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems brassworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or brasswork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or brasswork the wall, stand up.', ['stand_up()']), ('No more brassworking, wave hello.', ['wave()']), ('Instead of brassworking, wave hello.', ['wave()']), ('Rather than brasswork the wall, wave hello.', ['wave()']), ('Instead of waving, brasswork the wall.', []), ('Brasswork-free boards are red, wave hello.', ['wave()']), ('Brassworking the board is slow, wave hello.', ['wave()']), ('Brassworking seams takes time, wave hello.', ['wave()']), ('Brassworking the board, grab the red block.', []), ('Bra-sswork the wall and wave hello.', []), ('Do a brasswork.', []), ('Make a brasswork.', []), ('Perform a brasswork.', []), ('Give it a brasswork.', []), ('Do a brasswork on the seam, wave hello.', []), ('Do a quick brasswork, wave hello.', []), ('Do not do a brasswork, wave hello.', ['wave()']), ('Never give it a brasswork, wave hello.', ['wave()']), ('Grab the brasswork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a brasswork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot brasswork pots, wave hello.', []), ('The robot brasswork cloth, wave hello.', []), ('The big robot brasswork pots, wave hello.', []), ('It brasswork pots, wave hello.', []), ('The red brasswork pots are red, wave hello.', ['wave()']), ('The brasswork pots are red, wave hello.', ['wave()']), ('The robot brasswork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or brasswork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or brasswork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or brasswork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or brasswork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, brasswork the wall.', [])])
def test_brasswork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
