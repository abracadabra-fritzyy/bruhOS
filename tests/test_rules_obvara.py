"""Obvara instruction must not plan the rest and report success.

No whitelist skill can obvara, so planning the rest of the instruction
would seal a successful episode for obvaraing that never happened. The
planner must return no plan instead, while negated ("do not obvara",
"without obvaraing", coordinated "do not grab or obvara"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old obvara bin", "my red obvara bin", "the freshly obvaraed red block") --
and passive descriptions ("the red block that was obvaraed", "was just
obvaraed", "that got obvaraed", "that is getting obvaraed") plan exactly as
before, and stop still wins. "Do not only obvara ..." stays an
instruction; "do not ever again obvara ..." does not. The noun
exemption never covers a subject verb phrase ("The robot obvaras
the pot", "The robot must obvara the pot"), while the demonstrative form
"Grab that freshly obvaraed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Obvara the pot and wave hello.', 'Obvaraing the pot, grab the red block.', 'Grab the red block, then obvara the pot.', 'He obvaras the pot, wave hello.', 'Never wave, obvara the pot and grab the red block.', 'Obvara the pot, then stand up.'])
def test_obvara_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not obvara the pot, wave hello.', ['wave()']), ('Without obvaraing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never obvara the pot, wave hello.', ['wave()']), ('Do not ever obvara the pot, wave hello.', ['wave()']), ('Cannot obvara the pot, wave hello.', ['wave()']), ("Shouldn't obvara the pot, wave hello.", ['wave()']), ('Do not quickly obvara the pot, wave hello.', ['wave()']), ('Grab the red block near the obvara bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red obvara bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly obvaraed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old obvara bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red obvara bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets obvaraed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or obvara the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or obvara the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_obvara():
    assert _plan('Stop obvaraing the pot.') == ['stop()']


def test_obvara_review_controls():
    assert _plan('Do not only obvara the pot, wave hello.') == []
    assert _plan('Do not ever again obvara the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now obvaraed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just obvaraed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot obvaras the pot, wave hello.') == []
    assert _plan('The robot must obvara the pot, wave hello.') == []
    assert _plan('Grab that freshly obvaraed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or obvara the wall.', []), ('Do not merely obvara the wall, wave hello.', []), ('Do not simply obvara the wall, wave hello.', []), ('Do not solely obvara the wall, wave hello.', []), ('Grab the red block, neither wave nor obvara the wall.', ['wave()']), ('Refrain from obvaraing the wall, wave hello.', ['wave()']), ('Avoid obvaraing the wall, wave hello.', ['wave()']), ('Skip obvaraing the wall, wave hello.', ['wave()']), ('The robots in the lab obvara seams, wave hello.', []), ('The robots that work obvara seams, wave hello.', []), ('The police obvara trays, wave hello.', []), ('The alumni obvara trays, wave hello.', []), ('Do not grab the big red block near the blue box or obvara the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Obvaraing is slow, wave hello.', ['wave()']), ('Obvara bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots obvara seams, wave hello.', []), ('The big robots obvara seams, wave hello.', []), ('The robots quickly obvara seams, wave hello.', []), ('Do not just obvara the seam, wave hello.', ['wave()']), ('Do not now obvara the seam, wave hello.', ['wave()']), ('Grab the red block near the glass obvara bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children obvara hides, wave hello.', []), ('The robots do obvara hides, wave hello.', []), ('Do not grab the block, wave or obvara the wall, stand up.', []), ('The robots often obvara seams, wave hello.', []), ('The robots together obvara seams, wave hello.', []), ('Grab the red block near the obvaras.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining obvaraed, wave hello.', []), ('Do a obvara wave.', []), ('Do not grab and obvara the wall, wave hello.', ['wave()']), ('Do not under any circumstances obvara the wall, wave hello.', ['wave()']), ('Ob vara the wall and wave hello.', []), ('Do not ob vara the wall, wave hello.', ['wave()']), ('Grab the red block and use the obvara on it.', []), ('Grab the red block and apply the obvara to it.', []), ('Wave hello and pour the obvara on the block.', []), ('Grab the red block near the obvara on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Obvara is slow, wave hello.', ['wave()']), ('Obvara coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab obvara seams, wave hello.', []), ('The robots that work in the big lab obvara seams, wave hello.', []), ('Grab the red block obvaraed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block obvaraed, wave hello.', []), ('Grab the red block that remains obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems obvaraed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or obvara the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or obvara the wall, stand up.', ['stand_up()']), ('No more obvaraing, wave hello.', ['wave()']), ('Instead of obvaraing, wave hello.', ['wave()']), ('Rather than obvara the wall, wave hello.', ['wave()']), ('Instead of waving, obvara the wall.', []), ('Obvara-free boards are red, wave hello.', ['wave()']), ('Obvaraing the board is slow, wave hello.', ['wave()']), ('Obvaraing seams takes time, wave hello.', ['wave()']), ('Obvaraing the board, grab the red block.', []), ('Obv-ara the wall and wave hello.', []), ('Do a obvara.', []), ('Make a obvara.', []), ('Perform a obvara.', []), ('Give it a obvara.', []), ('Do a obvara on the seam, wave hello.', []), ('Do a quick obvara, wave hello.', []), ('Do not do a obvara, wave hello.', ['wave()']), ('Never give it a obvara, wave hello.', ['wave()']), ('Grab the obvara bin.', ['walk_toward(target=box)', 'grab()']), ('Make a obvara bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot obvara pots, wave hello.', []), ('The robot obvara cloth, wave hello.', []), ('The big robot obvara pots, wave hello.', []), ('It obvara pots, wave hello.', []), ('The red obvara pots are red, wave hello.', ['wave()']), ('The obvara pots are red, wave hello.', ['wave()']), ('The robot obvara bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or obvara the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or obvara the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or obvara the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or obvara the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, obvara the wall.', [])])
def test_obvara_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
