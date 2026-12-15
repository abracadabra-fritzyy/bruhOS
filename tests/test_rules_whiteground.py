"""Whiteground instruction must not plan the rest and report success.

No whitelist skill can whiteground, so planning the rest of the instruction
would seal a successful episode for whitegrounding that never happened. The
planner must return no plan instead, while negated ("do not whiteground",
"without whitegrounding", coordinated "do not grab or whiteground"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old whiteground bin", "my red whiteground bin", "the freshly whitegrounded red block") --
and passive descriptions ("the red block that was whitegrounded", "was just
whitegrounded", "that got whitegrounded", "that is getting whitegrounded") plan exactly as
before, and stop still wins. "Do not only whiteground ..." stays an
instruction; "do not ever again whiteground ..." does not. The noun
exemption never covers a subject verb phrase ("The robot whitegrounds
the plate", "The robot must whiteground the plate"), while the demonstrative form
"Grab that freshly whitegrounded red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Whiteground the plate and wave hello.', 'Whitegrounding the plate, grab the red block.', 'Grab the red block, then whiteground the plate.', 'He whitegrounds the plate, wave hello.', 'Never wave, whiteground the plate and grab the red block.', 'Whiteground the plate, then stand up.'])
def test_whiteground_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not whiteground the plate, wave hello.', ['wave()']), ('Without whitegrounding the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never whiteground the plate, wave hello.', ['wave()']), ('Do not ever whiteground the plate, wave hello.', ['wave()']), ('Cannot whiteground the plate, wave hello.', ['wave()']), ("Shouldn't whiteground the plate, wave hello.", ['wave()']), ('Do not quickly whiteground the plate, wave hello.', ['wave()']), ('Grab the red block near the whiteground bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red whiteground bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly whitegrounded red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old whiteground bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red whiteground bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets whitegrounded every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or whiteground the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or whiteground the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_whiteground():
    assert _plan('Stop whitegrounding the plate.') == ['stop()']


def test_whiteground_review_controls():
    assert _plan('Do not only whiteground the plate, wave hello.') == []
    assert _plan('Do not ever again whiteground the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now whitegrounded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just whitegrounded.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot whitegrounds the plate, wave hello.') == []
    assert _plan('The robot must whiteground the plate, wave hello.') == []
    assert _plan('Grab that freshly whitegrounded red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or whiteground the wall.', []), ('Do not merely whiteground the wall, wave hello.', []), ('Do not simply whiteground the wall, wave hello.', []), ('Do not solely whiteground the wall, wave hello.', []), ('Grab the red block, neither wave nor whiteground the wall.', ['wave()']), ('Refrain from whitegrounding the wall, wave hello.', ['wave()']), ('Avoid whitegrounding the wall, wave hello.', ['wave()']), ('Skip whitegrounding the wall, wave hello.', ['wave()']), ('The robots in the lab whiteground seams, wave hello.', []), ('The robots that work whiteground seams, wave hello.', []), ('The police whiteground trays, wave hello.', []), ('The alumni whiteground trays, wave hello.', []), ('Do not grab the big red block near the blue box or whiteground the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Whitegrounding is slow, wave hello.', ['wave()']), ('Whiteground bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots whiteground seams, wave hello.', []), ('The big robots whiteground seams, wave hello.', []), ('The robots quickly whiteground seams, wave hello.', []), ('Do not just whiteground the seam, wave hello.', ['wave()']), ('Do not now whiteground the seam, wave hello.', ['wave()']), ('Grab the red block near the glass whiteground bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children whiteground hides, wave hello.', []), ('The robots do whiteground hides, wave hello.', []), ('Do not grab the block, wave or whiteground the wall, stand up.', []), ('The robots often whiteground seams, wave hello.', []), ('The robots together whiteground seams, wave hello.', []), ('Grab the red block near the whitegrounds.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining whitegrounded, wave hello.', []), ('Do a whiteground wave.', []), ('Do not grab and whiteground the wall, wave hello.', ['wave()']), ('Do not under any circumstances whiteground the wall, wave hello.', ['wave()']), ('Wh iteground the wall and wave hello.', []), ('Do not wh iteground the wall, wave hello.', ['wave()']), ('Grab the red block and use the whiteground on it.', []), ('Grab the red block and apply the whiteground to it.', []), ('Wave hello and pour the whiteground on the block.', []), ('Grab the red block near the whiteground on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Whiteground is slow, wave hello.', ['wave()']), ('Whiteground coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab whiteground seams, wave hello.', []), ('The robots that work in the big lab whiteground seams, wave hello.', []), ('Grab the red block whitegrounded yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block whitegrounded, wave hello.', []), ('Grab the red block that remains whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems whitegrounded.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or whiteground the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or whiteground the wall, stand up.', ['stand_up()']), ('No more whitegrounding, wave hello.', ['wave()']), ('Instead of whitegrounding, wave hello.', ['wave()']), ('Rather than whiteground the wall, wave hello.', ['wave()']), ('Instead of waving, whiteground the wall.', []), ('Whiteground-free boards are red, wave hello.', ['wave()']), ('Whitegrounding the board is slow, wave hello.', ['wave()']), ('Whitegrounding seams takes time, wave hello.', ['wave()']), ('Whitegrounding the board, grab the red block.', []), ('Whi-teground the wall and wave hello.', []), ('Do a whiteground.', []), ('Make a whiteground.', []), ('Perform a whiteground.', []), ('Give it a whiteground.', []), ('Do a whiteground on the seam, wave hello.', []), ('Do a quick whiteground, wave hello.', []), ('Do not do a whiteground, wave hello.', ['wave()']), ('Never give it a whiteground, wave hello.', ['wave()']), ('Grab the whiteground bin.', ['walk_toward(target=box)', 'grab()']), ('Make a whiteground bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot whiteground pots, wave hello.', []), ('The robot whiteground cloth, wave hello.', []), ('The big robot whiteground pots, wave hello.', []), ('It whiteground pots, wave hello.', []), ('The red whiteground pots are red, wave hello.', ['wave()']), ('The whiteground pots are red, wave hello.', ['wave()']), ('The robot whiteground bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or whiteground the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or whiteground the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or whiteground the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or whiteground the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, whiteground the wall.', [])])
def test_whiteground_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
