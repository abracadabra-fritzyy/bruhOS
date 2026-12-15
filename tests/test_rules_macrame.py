"""Macrame instruction must not plan the rest and report success.

No whitelist skill can macrame, so planning the rest of the instruction
would seal a successful episode for macrameing that never happened. The
planner must return no plan instead, while negated ("do not macrame",
"without macrameing", coordinated "do not grab or macrame"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old macrame bin", "my red macrame bin", "the freshly macrameed red block") --
and passive descriptions ("the red block that was macrameed", "was just
macrameed", "that got macrameed", "that is getting macrameed") plan exactly as
before, and stop still wins. "Do not only macrame ..." stays an
instruction; "do not ever again macrame ..." does not. The noun
exemption never covers a subject verb phrase ("The robot macrames
the cord", "The robot must macrame the cord"), while the demonstrative form
"Grab that freshly macrameed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Macrame the cord and wave hello.', 'Macrameing the cord, grab the red block.', 'Grab the red block, then macrame the cord.', 'He macrames the cord, wave hello.', 'Never wave, macrame the cord and grab the red block.', 'Macrame the cord, then stand up.'])
def test_macrame_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not macrame the cord, wave hello.', ['wave()']), ('Without macrameing the cord, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never macrame the cord, wave hello.', ['wave()']), ('Do not ever macrame the cord, wave hello.', ['wave()']), ('Cannot macrame the cord, wave hello.', ['wave()']), ("Shouldn't macrame the cord, wave hello.", ['wave()']), ('Do not quickly macrame the cord, wave hello.', ['wave()']), ('Grab the red block near the macrame bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red macrame bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly macrameed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old macrame bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red macrame bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets macrameed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or macrame the cord, stand up.', ['stand_up()']), ('Do not grab the big red block or macrame the cord, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_macrame():
    assert _plan('Stop macrameing the cord.') == ['stop()']


def test_macrame_review_controls():
    assert _plan('Do not only macrame the cord, wave hello.') == []
    assert _plan('Do not ever again macrame the cord, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now macrameed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just macrameed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot macrames the cord, wave hello.') == []
    assert _plan('The robot must macrame the cord, wave hello.') == []
    assert _plan('Grab that freshly macrameed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or macrame the wall.', []), ('Do not merely macrame the wall, wave hello.', []), ('Do not simply macrame the wall, wave hello.', []), ('Do not solely macrame the wall, wave hello.', []), ('Grab the red block, neither wave nor macrame the wall.', ['wave()']), ('Refrain from macrameing the wall, wave hello.', ['wave()']), ('Avoid macrameing the wall, wave hello.', ['wave()']), ('Skip macrameing the wall, wave hello.', ['wave()']), ('The robots in the lab macrame seams, wave hello.', []), ('The robots that work macrame seams, wave hello.', []), ('The police macrame trays, wave hello.', []), ('The alumni macrame trays, wave hello.', []), ('Do not grab the big red block near the blue box or macrame the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Macrameing is slow, wave hello.', ['wave()']), ('Macrame bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots macrame seams, wave hello.', []), ('The big robots macrame seams, wave hello.', []), ('The robots quickly macrame seams, wave hello.', []), ('Do not just macrame the seam, wave hello.', ['wave()']), ('Do not now macrame the seam, wave hello.', ['wave()']), ('Grab the red block near the glass macrame bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children macrame hides, wave hello.', []), ('The robots do macrame hides, wave hello.', []), ('Do not grab the block, wave or macrame the wall, stand up.', []), ('The robots often macrame seams, wave hello.', []), ('The robots together macrame seams, wave hello.', []), ('Grab the red block near the macrames.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining macrameed, wave hello.', []), ('Do a macrame wave.', []), ('Do not grab and macrame the wall, wave hello.', ['wave()']), ('Do not under any circumstances macrame the wall, wave hello.', ['wave()']), ('Ma crame the wall and wave hello.', []), ('Do not ma crame the wall, wave hello.', ['wave()']), ('Grab the red block and use the macrame on it.', []), ('Grab the red block and apply the macrame to it.', []), ('Wave hello and pour the macrame on the block.', []), ('Grab the red block near the macrame on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Macrame is slow, wave hello.', ['wave()']), ('Macrame coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab macrame seams, wave hello.', []), ('The robots that work in the big lab macrame seams, wave hello.', []), ('Grab the red block macrameed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block macrameed, wave hello.', []), ('Grab the red block that remains macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems macrameed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or macrame the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or macrame the wall, stand up.', ['stand_up()']), ('No more macrameing, wave hello.', ['wave()']), ('Instead of macrameing, wave hello.', ['wave()']), ('Rather than macrame the wall, wave hello.', ['wave()']), ('Instead of waving, macrame the wall.', []), ('Macrame-free boards are red, wave hello.', ['wave()']), ('Macrameing the board is slow, wave hello.', ['wave()']), ('Macrameing seams takes time, wave hello.', ['wave()']), ('Macrameing the board, grab the red block.', []), ('Mac-rame the wall and wave hello.', []), ('Do a macrame.', []), ('Make a macrame.', []), ('Perform a macrame.', []), ('Give it a macrame.', []), ('Do a macrame on the seam, wave hello.', []), ('Do a quick macrame, wave hello.', []), ('Do not do a macrame, wave hello.', ['wave()']), ('Never give it a macrame, wave hello.', ['wave()']), ('Grab the macrame bin.', ['walk_toward(target=box)', 'grab()']), ('Make a macrame bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot macrame pots, wave hello.', []), ('The robot macrame cloth, wave hello.', []), ('The big robot macrame pots, wave hello.', []), ('It macrame pots, wave hello.', []), ('The red macrame pots are red, wave hello.', ['wave()']), ('The macrame pots are red, wave hello.', ['wave()']), ('The robot macrame bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or macrame the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or macrame the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or macrame the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or macrame the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, macrame the wall.', [])])
def test_macrame_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
