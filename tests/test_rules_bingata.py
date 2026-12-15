"""Bingata instruction must not plan the rest and report success.

No whitelist skill can bingata, so planning the rest of the instruction
would seal a successful episode for bingataing that never happened. The
planner must return no plan instead, while negated ("do not bingata",
"without bingataing", coordinated "do not grab or bingata"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old bingata bin", "my red bingata bin", "the freshly bingataed red block") --
and passive descriptions ("the red block that was bingataed", "was just
bingataed", "that got bingataed", "that is getting bingataed") plan exactly as
before, and stop still wins. "Do not only bingata ..." stays an
instruction; "do not ever again bingata ..." does not. The noun
exemption never covers a subject verb phrase ("The robot bingatas
the cloth", "The robot must bingata the cloth"), while the demonstrative form
"Grab that freshly bingataed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Bingata the cloth and wave hello.', 'Bingataing the cloth, grab the red block.', 'Grab the red block, then bingata the cloth.', 'He bingatas the cloth, wave hello.', 'Never wave, bingata the cloth and grab the red block.', 'Bingata the cloth, then stand up.'])
def test_bingata_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not bingata the cloth, wave hello.', ['wave()']), ('Without bingataing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never bingata the cloth, wave hello.', ['wave()']), ('Do not ever bingata the cloth, wave hello.', ['wave()']), ('Cannot bingata the cloth, wave hello.', ['wave()']), ("Shouldn't bingata the cloth, wave hello.", ['wave()']), ('Do not quickly bingata the cloth, wave hello.', ['wave()']), ('Grab the red block near the bingata bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red bingata bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly bingataed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old bingata bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red bingata bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets bingataed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or bingata the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or bingata the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_bingata():
    assert _plan('Stop bingataing the cloth.') == ['stop()']


def test_bingata_review_controls():
    assert _plan('Do not only bingata the cloth, wave hello.') == []
    assert _plan('Do not ever again bingata the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now bingataed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just bingataed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot bingatas the cloth, wave hello.') == []
    assert _plan('The robot must bingata the cloth, wave hello.') == []
    assert _plan('Grab that freshly bingataed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or bingata the wall.', []), ('Do not merely bingata the wall, wave hello.', []), ('Do not simply bingata the wall, wave hello.', []), ('Do not solely bingata the wall, wave hello.', []), ('Grab the red block, neither wave nor bingata the wall.', ['wave()']), ('Refrain from bingataing the wall, wave hello.', ['wave()']), ('Avoid bingataing the wall, wave hello.', ['wave()']), ('Skip bingataing the wall, wave hello.', ['wave()']), ('The robots in the lab bingata seams, wave hello.', []), ('The robots that work bingata seams, wave hello.', []), ('The police bingata trays, wave hello.', []), ('The alumni bingata trays, wave hello.', []), ('Do not grab the big red block near the blue box or bingata the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Bingataing is slow, wave hello.', ['wave()']), ('Bingata bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots bingata seams, wave hello.', []), ('The big robots bingata seams, wave hello.', []), ('The robots quickly bingata seams, wave hello.', []), ('Do not just bingata the seam, wave hello.', ['wave()']), ('Do not now bingata the seam, wave hello.', ['wave()']), ('Grab the red block near the glass bingata bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children bingata hides, wave hello.', []), ('The robots do bingata hides, wave hello.', []), ('Do not grab the block, wave or bingata the wall, stand up.', []), ('The robots often bingata seams, wave hello.', []), ('The robots together bingata seams, wave hello.', []), ('Grab the red block near the bingatas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining bingataed, wave hello.', []), ('Do a bingata wave.', []), ('Do not grab and bingata the wall, wave hello.', ['wave()']), ('Do not under any circumstances bingata the wall, wave hello.', ['wave()']), ('Bi ngata the wall and wave hello.', []), ('Do not bi ngata the wall, wave hello.', ['wave()']), ('Grab the red block and use the bingata on it.', []), ('Grab the red block and apply the bingata to it.', []), ('Wave hello and pour the bingata on the block.', []), ('Grab the red block near the bingata on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Bingata is slow, wave hello.', ['wave()']), ('Bingata coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab bingata seams, wave hello.', []), ('The robots that work in the big lab bingata seams, wave hello.', []), ('Grab the red block bingataed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block bingataed, wave hello.', []), ('Grab the red block that remains bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems bingataed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or bingata the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or bingata the wall, stand up.', ['stand_up()']), ('No more bingataing, wave hello.', ['wave()']), ('Instead of bingataing, wave hello.', ['wave()']), ('Rather than bingata the wall, wave hello.', ['wave()']), ('Instead of waving, bingata the wall.', []), ('Bingata-free boards are red, wave hello.', ['wave()']), ('Bingataing the board is slow, wave hello.', ['wave()']), ('Bingataing seams takes time, wave hello.', ['wave()']), ('Bingataing the board, grab the red block.', []), ('Bin-gata the wall and wave hello.', []), ('Do a bingata.', []), ('Make a bingata.', []), ('Perform a bingata.', []), ('Give it a bingata.', []), ('Do a bingata on the seam, wave hello.', []), ('Do a quick bingata, wave hello.', []), ('Do not do a bingata, wave hello.', ['wave()']), ('Never give it a bingata, wave hello.', ['wave()']), ('Grab the bingata bin.', ['walk_toward(target=box)', 'grab()']), ('Make a bingata bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot bingata pots, wave hello.', []), ('The robot bingata cloth, wave hello.', []), ('The big robot bingata pots, wave hello.', []), ('It bingata pots, wave hello.', []), ('The red bingata pots are red, wave hello.', ['wave()']), ('The bingata pots are red, wave hello.', ['wave()']), ('The robot bingata bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or bingata the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or bingata the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or bingata the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or bingata the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, bingata the wall.', [])])
def test_bingata_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
