"""Chiaroscuro instruction must not plan the rest and report success.

No whitelist skill can chiaroscuro, so planning the rest of the instruction
would seal a successful episode for chiaroscuroing that never happened. The
planner must return no plan instead, while negated ("do not chiaroscuro",
"without chiaroscuroing", coordinated "do not grab or chiaroscuro"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old chiaroscuro bin", "my red chiaroscuro bin", "the freshly chiaroscuroed red block") --
and passive descriptions ("the red block that was chiaroscuroed", "was just
chiaroscuroed", "that got chiaroscuroed", "that is getting chiaroscuroed") plan exactly as
before, and stop still wins. "Do not only chiaroscuro ..." stays an
instruction; "do not ever again chiaroscuro ..." does not. The noun
exemption never covers a subject verb phrase ("The robot chiaroscuros
the canvas", "The robot must chiaroscuro the canvas"), while the demonstrative form
"Grab that freshly chiaroscuroed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Chiaroscuro the canvas and wave hello.', 'Chiaroscuroing the canvas, grab the red block.', 'Grab the red block, then chiaroscuro the canvas.', 'He chiaroscuros the canvas, wave hello.', 'Never wave, chiaroscuro the canvas and grab the red block.', 'Chiaroscuro the canvas, then stand up.'])
def test_chiaroscuro_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not chiaroscuro the canvas, wave hello.', ['wave()']), ('Without chiaroscuroing the canvas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never chiaroscuro the canvas, wave hello.', ['wave()']), ('Do not ever chiaroscuro the canvas, wave hello.', ['wave()']), ('Cannot chiaroscuro the canvas, wave hello.', ['wave()']), ("Shouldn't chiaroscuro the canvas, wave hello.", ['wave()']), ('Do not quickly chiaroscuro the canvas, wave hello.', ['wave()']), ('Grab the red block near the chiaroscuro bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red chiaroscuro bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly chiaroscuroed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old chiaroscuro bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red chiaroscuro bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets chiaroscuroed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or chiaroscuro the canvas, stand up.', ['stand_up()']), ('Do not grab the big red block or chiaroscuro the canvas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_chiaroscuro():
    assert _plan('Stop chiaroscuroing the canvas.') == ['stop()']


def test_chiaroscuro_review_controls():
    assert _plan('Do not only chiaroscuro the canvas, wave hello.') == []
    assert _plan('Do not ever again chiaroscuro the canvas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now chiaroscuroed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just chiaroscuroed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot chiaroscuros the canvas, wave hello.') == []
    assert _plan('The robot must chiaroscuro the canvas, wave hello.') == []
    assert _plan('Grab that freshly chiaroscuroed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or chiaroscuro the wall.', []), ('Do not merely chiaroscuro the wall, wave hello.', []), ('Do not simply chiaroscuro the wall, wave hello.', []), ('Do not solely chiaroscuro the wall, wave hello.', []), ('Grab the red block, neither wave nor chiaroscuro the wall.', ['wave()']), ('Refrain from chiaroscuroing the wall, wave hello.', ['wave()']), ('Avoid chiaroscuroing the wall, wave hello.', ['wave()']), ('Skip chiaroscuroing the wall, wave hello.', ['wave()']), ('The robots in the lab chiaroscuro seams, wave hello.', []), ('The robots that work chiaroscuro seams, wave hello.', []), ('The police chiaroscuro trays, wave hello.', []), ('The alumni chiaroscuro trays, wave hello.', []), ('Do not grab the big red block near the blue box or chiaroscuro the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Chiaroscuroing is slow, wave hello.', ['wave()']), ('Chiaroscuro bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots chiaroscuro seams, wave hello.', []), ('The big robots chiaroscuro seams, wave hello.', []), ('The robots quickly chiaroscuro seams, wave hello.', []), ('Do not just chiaroscuro the seam, wave hello.', ['wave()']), ('Do not now chiaroscuro the seam, wave hello.', ['wave()']), ('Grab the red block near the glass chiaroscuro bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children chiaroscuro hides, wave hello.', []), ('The robots do chiaroscuro hides, wave hello.', []), ('Do not grab the block, wave or chiaroscuro the wall, stand up.', []), ('The robots often chiaroscuro seams, wave hello.', []), ('The robots together chiaroscuro seams, wave hello.', []), ('Grab the red block near the chiaroscuros.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining chiaroscuroed, wave hello.', []), ('Do a chiaroscuro wave.', []), ('Do not grab and chiaroscuro the wall, wave hello.', ['wave()']), ('Do not under any circumstances chiaroscuro the wall, wave hello.', ['wave()']), ('Ch iaroscuro the wall and wave hello.', []), ('Do not ch iaroscuro the wall, wave hello.', ['wave()']), ('Grab the red block and use the chiaroscuro on it.', []), ('Grab the red block and apply the chiaroscuro to it.', []), ('Wave hello and pour the chiaroscuro on the block.', []), ('Grab the red block near the chiaroscuro on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Chiaroscuro is slow, wave hello.', ['wave()']), ('Chiaroscuro coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab chiaroscuro seams, wave hello.', []), ('The robots that work in the big lab chiaroscuro seams, wave hello.', []), ('Grab the red block chiaroscuroed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block chiaroscuroed, wave hello.', []), ('Grab the red block that remains chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems chiaroscuroed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or chiaroscuro the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or chiaroscuro the wall, stand up.', ['stand_up()']), ('No more chiaroscuroing, wave hello.', ['wave()']), ('Instead of chiaroscuroing, wave hello.', ['wave()']), ('Rather than chiaroscuro the wall, wave hello.', ['wave()']), ('Instead of waving, chiaroscuro the wall.', []), ('Chiaroscuro-free boards are red, wave hello.', ['wave()']), ('Chiaroscuroing the board is slow, wave hello.', ['wave()']), ('Chiaroscuroing seams takes time, wave hello.', ['wave()']), ('Chiaroscuroing the board, grab the red block.', []), ('Chi-aroscuro the wall and wave hello.', []), ('Do a chiaroscuro.', []), ('Make a chiaroscuro.', []), ('Perform a chiaroscuro.', []), ('Give it a chiaroscuro.', []), ('Do a chiaroscuro on the seam, wave hello.', []), ('Do a quick chiaroscuro, wave hello.', []), ('Do not do a chiaroscuro, wave hello.', ['wave()']), ('Never give it a chiaroscuro, wave hello.', ['wave()']), ('Grab the chiaroscuro bin.', ['walk_toward(target=box)', 'grab()']), ('Make a chiaroscuro bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot chiaroscuro pots, wave hello.', []), ('The robot chiaroscuro cloth, wave hello.', []), ('The big robot chiaroscuro pots, wave hello.', []), ('It chiaroscuro pots, wave hello.', []), ('The red chiaroscuro pots are red, wave hello.', ['wave()']), ('The chiaroscuro pots are red, wave hello.', ['wave()']), ('The robot chiaroscuro bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or chiaroscuro the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or chiaroscuro the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or chiaroscuro the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or chiaroscuro the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, chiaroscuro the wall.', [])])
def test_chiaroscuro_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
