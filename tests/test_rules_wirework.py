"""Wirework instruction must not plan the rest and report success.

No whitelist skill can wirework, so planning the rest of the instruction
would seal a successful episode for wireworking that never happened. The
planner must return no plan instead, while negated ("do not wirework",
"without wireworking", coordinated "do not grab or wirework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old wirework bin", "my red wirework bin", "the freshly wireworked red block") --
and passive descriptions ("the red block that was wireworked", "was just
wireworked", "that got wireworked", "that is getting wireworked") plan exactly as
before, and stop still wins. "Do not only wirework ..." stays an
instruction; "do not ever again wirework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot wireworks
the basket", "The robot must wirework the basket"), while the demonstrative form
"Grab that freshly wireworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Wirework the basket and wave hello.', 'Wireworking the basket, grab the red block.', 'Grab the red block, then wirework the basket.', 'He wireworks the basket, wave hello.', 'Never wave, wirework the basket and grab the red block.', 'Wirework the basket, then stand up.'])
def test_wirework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not wirework the basket, wave hello.', ['wave()']), ('Without wireworking the basket, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never wirework the basket, wave hello.', ['wave()']), ('Do not ever wirework the basket, wave hello.', ['wave()']), ('Cannot wirework the basket, wave hello.', ['wave()']), ("Shouldn't wirework the basket, wave hello.", ['wave()']), ('Do not quickly wirework the basket, wave hello.', ['wave()']), ('Grab the red block near the wirework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red wirework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly wireworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old wirework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red wirework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets wireworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wirework the basket, stand up.', ['stand_up()']), ('Do not grab the big red block or wirework the basket, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_wirework():
    assert _plan('Stop wireworking the basket.') == ['stop()']


def test_wirework_review_controls():
    assert _plan('Do not only wirework the basket, wave hello.') == []
    assert _plan('Do not ever again wirework the basket, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now wireworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just wireworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot wireworks the basket, wave hello.') == []
    assert _plan('The robot must wirework the basket, wave hello.') == []
    assert _plan('Grab that freshly wireworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or wirework the wall.', []), ('Do not merely wirework the wall, wave hello.', []), ('Do not simply wirework the wall, wave hello.', []), ('Do not solely wirework the wall, wave hello.', []), ('Grab the red block, neither wave nor wirework the wall.', ['wave()']), ('Refrain from wireworking the wall, wave hello.', ['wave()']), ('Avoid wireworking the wall, wave hello.', ['wave()']), ('Skip wireworking the wall, wave hello.', ['wave()']), ('The robots in the lab wirework seams, wave hello.', []), ('The robots that work wirework seams, wave hello.', []), ('The police wirework trays, wave hello.', []), ('The alumni wirework trays, wave hello.', []), ('Do not grab the big red block near the blue box or wirework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Wireworking is slow, wave hello.', ['wave()']), ('Wirework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots wirework seams, wave hello.', []), ('The big robots wirework seams, wave hello.', []), ('The robots quickly wirework seams, wave hello.', []), ('Do not just wirework the seam, wave hello.', ['wave()']), ('Do not now wirework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass wirework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children wirework hides, wave hello.', []), ('The robots do wirework hides, wave hello.', []), ('Do not grab the block, wave or wirework the wall, stand up.', []), ('The robots often wirework seams, wave hello.', []), ('The robots together wirework seams, wave hello.', []), ('Grab the red block near the wireworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining wireworked, wave hello.', []), ('Do a wirework wave.', []), ('Do not grab and wirework the wall, wave hello.', ['wave()']), ('Do not under any circumstances wirework the wall, wave hello.', ['wave()']), ('Wi rework the wall and wave hello.', []), ('Do not wi rework the wall, wave hello.', ['wave()']), ('Grab the red block and use the wirework on it.', []), ('Grab the red block and apply the wirework to it.', []), ('Wave hello and pour the wirework on the block.', []), ('Grab the red block near the wirework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Wirework is slow, wave hello.', ['wave()']), ('Wirework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab wirework seams, wave hello.', []), ('The robots that work in the big lab wirework seams, wave hello.', []), ('Grab the red block wireworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block wireworked, wave hello.', []), ('Grab the red block that remains wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems wireworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or wirework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or wirework the wall, stand up.', ['stand_up()']), ('No more wireworking, wave hello.', ['wave()']), ('Instead of wireworking, wave hello.', ['wave()']), ('Rather than wirework the wall, wave hello.', ['wave()']), ('Instead of waving, wirework the wall.', []), ('Wirework-free boards are red, wave hello.', ['wave()']), ('Wireworking the board is slow, wave hello.', ['wave()']), ('Wireworking seams takes time, wave hello.', ['wave()']), ('Wireworking the board, grab the red block.', []), ('Wir-ework the wall and wave hello.', []), ('Do a wirework.', []), ('Make a wirework.', []), ('Perform a wirework.', []), ('Give it a wirework.', []), ('Do a wirework on the seam, wave hello.', []), ('Do a quick wirework, wave hello.', []), ('Do not do a wirework, wave hello.', ['wave()']), ('Never give it a wirework, wave hello.', ['wave()']), ('Grab the wirework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a wirework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot wirework pots, wave hello.', []), ('The robot wirework cloth, wave hello.', []), ('The big robot wirework pots, wave hello.', []), ('It wirework pots, wave hello.', []), ('The red wirework pots are red, wave hello.', ['wave()']), ('The wirework pots are red, wave hello.', ['wave()']), ('The robot wirework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or wirework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or wirework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or wirework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or wirework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, wirework the wall.', [])])
def test_wirework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
