"""Fresco instruction must not plan the rest and report success.

No whitelist skill can fresco, so planning the rest of the instruction
would seal a successful episode for frescoing that never happened. The
planner must return no plan instead, while negated ("do not fresco",
"without frescoing", coordinated "do not grab or fresco"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old fresco bin", "my red fresco bin", "the freshly frescoed red block") --
and passive descriptions ("the red block that was frescoed", "was just
frescoed", "that got frescoed", "that is getting frescoed") plan exactly as
before, and stop still wins. "Do not only fresco ..." stays an
instruction; "do not ever again fresco ..." does not. The noun
exemption never covers a subject verb phrase ("The robot frescos
the wall", "The robot must fresco the wall"), while the demonstrative form
"Grab that freshly frescoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Fresco the wall and wave hello.', 'Frescoing the wall, grab the red block.', 'Grab the red block, then fresco the wall.', 'He frescos the wall, wave hello.', 'Never wave, fresco the wall and grab the red block.', 'Fresco the wall, then stand up.'])
def test_fresco_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not fresco the wall, wave hello.', ['wave()']), ('Without frescoing the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never fresco the wall, wave hello.', ['wave()']), ('Do not ever fresco the wall, wave hello.', ['wave()']), ('Cannot fresco the wall, wave hello.', ['wave()']), ("Shouldn't fresco the wall, wave hello.", ['wave()']), ('Do not quickly fresco the wall, wave hello.', ['wave()']), ('Grab the red block near the fresco bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red fresco bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly frescoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old fresco bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red fresco bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets frescoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or fresco the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or fresco the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_fresco():
    assert _plan('Stop frescoing the wall.') == ['stop()']


def test_fresco_review_controls():
    assert _plan('Do not only fresco the wall, wave hello.') == []
    assert _plan('Do not ever again fresco the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now frescoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just frescoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot frescos the wall, wave hello.') == []
    assert _plan('The robot must fresco the wall, wave hello.') == []
    assert _plan('Grab that freshly frescoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or fresco the wall.', []), ('Do not merely fresco the wall, wave hello.', []), ('Do not simply fresco the wall, wave hello.', []), ('Do not solely fresco the wall, wave hello.', []), ('Grab the red block, neither wave nor fresco the wall.', ['wave()']), ('Refrain from frescoing the wall, wave hello.', ['wave()']), ('Avoid frescoing the wall, wave hello.', ['wave()']), ('Skip frescoing the wall, wave hello.', ['wave()']), ('The robots in the lab fresco seams, wave hello.', []), ('The robots that work fresco seams, wave hello.', []), ('The police fresco trays, wave hello.', []), ('The alumni fresco trays, wave hello.', []), ('Do not grab the big red block near the blue box or fresco the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Frescoing is slow, wave hello.', ['wave()']), ('Fresco bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots fresco seams, wave hello.', []), ('The big robots fresco seams, wave hello.', []), ('The robots quickly fresco seams, wave hello.', []), ('Do not just fresco the seam, wave hello.', ['wave()']), ('Do not now fresco the seam, wave hello.', ['wave()']), ('Grab the red block near the glass fresco bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children fresco hides, wave hello.', []), ('The robots do fresco hides, wave hello.', []), ('Do not grab the block, wave or fresco the wall, stand up.', []), ('The robots often fresco seams, wave hello.', []), ('The robots together fresco seams, wave hello.', []), ('Grab the red block near the frescos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining frescoed, wave hello.', []), ('Do a fresco wave.', []), ('Do not grab and fresco the wall, wave hello.', ['wave()']), ('Do not under any circumstances fresco the wall, wave hello.', ['wave()']), ('Fr esco the wall and wave hello.', []), ('Do not fr esco the wall, wave hello.', ['wave()']), ('Grab the red block and use the fresco on it.', []), ('Grab the red block and apply the fresco to it.', []), ('Wave hello and pour the fresco on the block.', []), ('Grab the red block near the fresco on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Fresco is slow, wave hello.', ['wave()']), ('Fresco coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab fresco seams, wave hello.', []), ('The robots that work in the big lab fresco seams, wave hello.', []), ('Grab the red block frescoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block frescoed, wave hello.', []), ('Grab the red block that remains frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems frescoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or fresco the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or fresco the wall, stand up.', ['stand_up()']), ('No more frescoing, wave hello.', ['wave()']), ('Instead of frescoing, wave hello.', ['wave()']), ('Rather than fresco the wall, wave hello.', ['wave()']), ('Instead of waving, fresco the wall.', []), ('Fresco-free boards are red, wave hello.', ['wave()']), ('Frescoing the board is slow, wave hello.', ['wave()']), ('Frescoing seams takes time, wave hello.', ['wave()']), ('Frescoing the board, grab the red block.', []), ('Fre-sco the wall and wave hello.', []), ('Do a fresco.', []), ('Make a fresco.', []), ('Perform a fresco.', []), ('Give it a fresco.', []), ('Do a fresco on the seam, wave hello.', []), ('Do a quick fresco, wave hello.', []), ('Do not do a fresco, wave hello.', ['wave()']), ('Never give it a fresco, wave hello.', ['wave()']), ('Grab the fresco bin.', ['walk_toward(target=box)', 'grab()']), ('Make a fresco bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot fresco pots, wave hello.', []), ('The robot fresco cloth, wave hello.', []), ('The big robot fresco pots, wave hello.', []), ('It fresco pots, wave hello.', []), ('The red fresco pots are red, wave hello.', ['wave()']), ('The fresco pots are red, wave hello.', ['wave()']), ('The robot fresco bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or fresco the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or fresco the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or fresco the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or fresco the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, fresco the wall.', [])])
def test_fresco_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
