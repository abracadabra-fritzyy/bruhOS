"""Rushwork instruction must not plan the rest and report success.

No whitelist skill can rushwork, so planning the rest of the instruction
would seal a successful episode for rushworking that never happened. The
planner must return no plan instead, while negated ("do not rushwork",
"without rushworking", coordinated "do not grab or rushwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old rushwork bin", "my red rushwork bin", "the freshly rushworked red block") --
and passive descriptions ("the red block that was rushworked", "was just
rushworked", "that got rushworked", "that is getting rushworked") plan exactly as
before, and stop still wins. "Do not only rushwork ..." stays an
instruction; "do not ever again rushwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot rushworks
the mat", "The robot must rushwork the mat"), while the demonstrative form
"Grab that freshly rushworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Rushwork the mat and wave hello.', 'Rushworking the mat, grab the red block.', 'Grab the red block, then rushwork the mat.', 'He rushworks the mat, wave hello.', 'Never wave, rushwork the mat and grab the red block.', 'Rushwork the mat, then stand up.'])
def test_rushwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not rushwork the mat, wave hello.', ['wave()']), ('Without rushworking the mat, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never rushwork the mat, wave hello.', ['wave()']), ('Do not ever rushwork the mat, wave hello.', ['wave()']), ('Cannot rushwork the mat, wave hello.', ['wave()']), ("Shouldn't rushwork the mat, wave hello.", ['wave()']), ('Do not quickly rushwork the mat, wave hello.', ['wave()']), ('Grab the red block near the rushwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red rushwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly rushworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old rushwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red rushwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets rushworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or rushwork the mat, stand up.', ['stand_up()']), ('Do not grab the big red block or rushwork the mat, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_rushwork():
    assert _plan('Stop rushworking the mat.') == ['stop()']


def test_rushwork_review_controls():
    assert _plan('Do not only rushwork the mat, wave hello.') == []
    assert _plan('Do not ever again rushwork the mat, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now rushworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just rushworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot rushworks the mat, wave hello.') == []
    assert _plan('The robot must rushwork the mat, wave hello.') == []
    assert _plan('Grab that freshly rushworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or rushwork the wall.', []), ('Do not merely rushwork the wall, wave hello.', []), ('Do not simply rushwork the wall, wave hello.', []), ('Do not solely rushwork the wall, wave hello.', []), ('Grab the red block, neither wave nor rushwork the wall.', ['wave()']), ('Refrain from rushworking the wall, wave hello.', ['wave()']), ('Avoid rushworking the wall, wave hello.', ['wave()']), ('Skip rushworking the wall, wave hello.', ['wave()']), ('The robots in the lab rushwork seams, wave hello.', []), ('The robots that work rushwork seams, wave hello.', []), ('The police rushwork trays, wave hello.', []), ('The alumni rushwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or rushwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Rushworking is slow, wave hello.', ['wave()']), ('Rushwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots rushwork seams, wave hello.', []), ('The big robots rushwork seams, wave hello.', []), ('The robots quickly rushwork seams, wave hello.', []), ('Do not just rushwork the seam, wave hello.', ['wave()']), ('Do not now rushwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass rushwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children rushwork hides, wave hello.', []), ('The robots do rushwork hides, wave hello.', []), ('Do not grab the block, wave or rushwork the wall, stand up.', []), ('The robots often rushwork seams, wave hello.', []), ('The robots together rushwork seams, wave hello.', []), ('Grab the red block near the rushworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining rushworked, wave hello.', []), ('Do a rushwork wave.', []), ('Do not grab and rushwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances rushwork the wall, wave hello.', ['wave()']), ('Ru shwork the wall and wave hello.', []), ('Do not ru shwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the rushwork on it.', []), ('Grab the red block and apply the rushwork to it.', []), ('Wave hello and pour the rushwork on the block.', []), ('Grab the red block near the rushwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Rushwork is slow, wave hello.', ['wave()']), ('Rushwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab rushwork seams, wave hello.', []), ('The robots that work in the big lab rushwork seams, wave hello.', []), ('Grab the red block rushworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block rushworked, wave hello.', []), ('Grab the red block that remains rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems rushworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or rushwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or rushwork the wall, stand up.', ['stand_up()']), ('No more rushworking, wave hello.', ['wave()']), ('Instead of rushworking, wave hello.', ['wave()']), ('Rather than rushwork the wall, wave hello.', ['wave()']), ('Instead of waving, rushwork the wall.', []), ('Rushwork-free boards are red, wave hello.', ['wave()']), ('Rushworking the board is slow, wave hello.', ['wave()']), ('Rushworking seams takes time, wave hello.', ['wave()']), ('Rushworking the board, grab the red block.', []), ('Rus-hwork the wall and wave hello.', []), ('Do a rushwork.', []), ('Make a rushwork.', []), ('Perform a rushwork.', []), ('Give it a rushwork.', []), ('Do a rushwork on the seam, wave hello.', []), ('Do a quick rushwork, wave hello.', []), ('Do not do a rushwork, wave hello.', ['wave()']), ('Never give it a rushwork, wave hello.', ['wave()']), ('Grab the rushwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a rushwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot rushwork pots, wave hello.', []), ('The robot rushwork cloth, wave hello.', []), ('The big robot rushwork pots, wave hello.', []), ('It rushwork pots, wave hello.', []), ('The red rushwork pots are red, wave hello.', ['wave()']), ('The rushwork pots are red, wave hello.', ['wave()']), ('The robot rushwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or rushwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or rushwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or rushwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or rushwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, rushwork the wall.', [])])
def test_rushwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
