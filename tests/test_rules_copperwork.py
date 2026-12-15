"""Copperwork instruction must not plan the rest and report success.

No whitelist skill can copperwork, so planning the rest of the instruction
would seal a successful episode for copperworking that never happened. The
planner must return no plan instead, while negated ("do not copperwork",
"without copperworking", coordinated "do not grab or copperwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old copperwork bin", "my red copperwork bin", "the freshly copperworked red block") --
and passive descriptions ("the red block that was copperworked", "was just
copperworked", "that got copperworked", "that is getting copperworked") plan exactly as
before, and stop still wins. "Do not only copperwork ..." stays an
instruction; "do not ever again copperwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot copperworks
the pot", "The robot must copperwork the pot"), while the demonstrative form
"Grab that freshly copperworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Copperwork the pot and wave hello.', 'Copperworking the pot, grab the red block.', 'Grab the red block, then copperwork the pot.', 'He copperworks the pot, wave hello.', 'Never wave, copperwork the pot and grab the red block.', 'Copperwork the pot, then stand up.'])
def test_copperwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not copperwork the pot, wave hello.', ['wave()']), ('Without copperworking the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never copperwork the pot, wave hello.', ['wave()']), ('Do not ever copperwork the pot, wave hello.', ['wave()']), ('Cannot copperwork the pot, wave hello.', ['wave()']), ("Shouldn't copperwork the pot, wave hello.", ['wave()']), ('Do not quickly copperwork the pot, wave hello.', ['wave()']), ('Grab the red block near the copperwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red copperwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly copperworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old copperwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red copperwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets copperworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or copperwork the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or copperwork the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_copperwork():
    assert _plan('Stop copperworking the pot.') == ['stop()']


def test_copperwork_review_controls():
    assert _plan('Do not only copperwork the pot, wave hello.') == []
    assert _plan('Do not ever again copperwork the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now copperworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just copperworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot copperworks the pot, wave hello.') == []
    assert _plan('The robot must copperwork the pot, wave hello.') == []
    assert _plan('Grab that freshly copperworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or copperwork the wall.', []), ('Do not merely copperwork the wall, wave hello.', []), ('Do not simply copperwork the wall, wave hello.', []), ('Do not solely copperwork the wall, wave hello.', []), ('Grab the red block, neither wave nor copperwork the wall.', ['wave()']), ('Refrain from copperworking the wall, wave hello.', ['wave()']), ('Avoid copperworking the wall, wave hello.', ['wave()']), ('Skip copperworking the wall, wave hello.', ['wave()']), ('The robots in the lab copperwork seams, wave hello.', []), ('The robots that work copperwork seams, wave hello.', []), ('The police copperwork trays, wave hello.', []), ('The alumni copperwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or copperwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Copperworking is slow, wave hello.', ['wave()']), ('Copperwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots copperwork seams, wave hello.', []), ('The big robots copperwork seams, wave hello.', []), ('The robots quickly copperwork seams, wave hello.', []), ('Do not just copperwork the seam, wave hello.', ['wave()']), ('Do not now copperwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass copperwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children copperwork hides, wave hello.', []), ('The robots do copperwork hides, wave hello.', []), ('Do not grab the block, wave or copperwork the wall, stand up.', []), ('The robots often copperwork seams, wave hello.', []), ('The robots together copperwork seams, wave hello.', []), ('Grab the red block near the copperworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining copperworked, wave hello.', []), ('Do a copperwork wave.', []), ('Do not grab and copperwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances copperwork the wall, wave hello.', ['wave()']), ('Co pperwork the wall and wave hello.', []), ('Do not co pperwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the copperwork on it.', []), ('Grab the red block and apply the copperwork to it.', []), ('Wave hello and pour the copperwork on the block.', []), ('Grab the red block near the copperwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Copperwork is slow, wave hello.', ['wave()']), ('Copperwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab copperwork seams, wave hello.', []), ('The robots that work in the big lab copperwork seams, wave hello.', []), ('Grab the red block copperworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block copperworked, wave hello.', []), ('Grab the red block that remains copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems copperworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or copperwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or copperwork the wall, stand up.', ['stand_up()']), ('No more copperworking, wave hello.', ['wave()']), ('Instead of copperworking, wave hello.', ['wave()']), ('Rather than copperwork the wall, wave hello.', ['wave()']), ('Instead of waving, copperwork the wall.', []), ('Copperwork-free boards are red, wave hello.', ['wave()']), ('Copperworking the board is slow, wave hello.', ['wave()']), ('Copperworking seams takes time, wave hello.', ['wave()']), ('Copperworking the board, grab the red block.', []), ('Cop-perwork the wall and wave hello.', []), ('Do a copperwork.', []), ('Make a copperwork.', []), ('Perform a copperwork.', []), ('Give it a copperwork.', []), ('Do a copperwork on the seam, wave hello.', []), ('Do a quick copperwork, wave hello.', []), ('Do not do a copperwork, wave hello.', ['wave()']), ('Never give it a copperwork, wave hello.', ['wave()']), ('Grab the copperwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a copperwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot copperwork pots, wave hello.', []), ('The robot copperwork cloth, wave hello.', []), ('The big robot copperwork pots, wave hello.', []), ('It copperwork pots, wave hello.', []), ('The red copperwork pots are red, wave hello.', ['wave()']), ('The copperwork pots are red, wave hello.', ['wave()']), ('The robot copperwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or copperwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or copperwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or copperwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or copperwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, copperwork the wall.', [])])
def test_copperwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
