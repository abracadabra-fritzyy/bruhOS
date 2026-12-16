"""Canework instruction must not plan the rest and report success.

No whitelist skill can canework, so planning the rest of the instruction
would seal a successful episode for caneworking that never happened. The
planner must return no plan instead, while negated ("do not canework",
"without caneworking", coordinated "do not grab or canework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old canework bin", "my red canework bin", "the freshly caneworked red block") --
and passive descriptions ("the red block that was caneworked", "was just
caneworked", "that got caneworked", "that is getting caneworked") plan exactly as
before, and stop still wins. "Do not only canework ..." stays an
instruction; "do not ever again canework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot caneworks
the chair", "The robot must canework the chair"), while the demonstrative form
"Grab that freshly caneworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Canework the chair and wave hello.', 'Caneworking the chair, grab the red block.', 'Grab the red block, then canework the chair.', 'He caneworks the chair, wave hello.', 'Never wave, canework the chair and grab the red block.', 'Canework the chair, then stand up.'])
def test_canework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not canework the chair, wave hello.', ['wave()']), ('Without caneworking the chair, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never canework the chair, wave hello.', ['wave()']), ('Do not ever canework the chair, wave hello.', ['wave()']), ('Cannot canework the chair, wave hello.', ['wave()']), ("Shouldn't canework the chair, wave hello.", ['wave()']), ('Do not quickly canework the chair, wave hello.', ['wave()']), ('Grab the red block near the canework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red canework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly caneworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old canework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red canework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets caneworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or canework the chair, stand up.', ['stand_up()']), ('Do not grab the big red block or canework the chair, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_canework():
    assert _plan('Stop caneworking the chair.') == ['stop()']


def test_canework_review_controls():
    assert _plan('Do not only canework the chair, wave hello.') == []
    assert _plan('Do not ever again canework the chair, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now caneworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just caneworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot caneworks the chair, wave hello.') == []
    assert _plan('The robot must canework the chair, wave hello.') == []
    assert _plan('Grab that freshly caneworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or canework the wall.', []), ('Do not merely canework the wall, wave hello.', []), ('Do not simply canework the wall, wave hello.', []), ('Do not solely canework the wall, wave hello.', []), ('Grab the red block, neither wave nor canework the wall.', ['wave()']), ('Refrain from caneworking the wall, wave hello.', ['wave()']), ('Avoid caneworking the wall, wave hello.', ['wave()']), ('Skip caneworking the wall, wave hello.', ['wave()']), ('The robots in the lab canework seams, wave hello.', []), ('The robots that work canework seams, wave hello.', []), ('The police canework trays, wave hello.', []), ('The alumni canework trays, wave hello.', []), ('Do not grab the big red block near the blue box or canework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Caneworking is slow, wave hello.', ['wave()']), ('Canework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots canework seams, wave hello.', []), ('The big robots canework seams, wave hello.', []), ('The robots quickly canework seams, wave hello.', []), ('Do not just canework the seam, wave hello.', ['wave()']), ('Do not now canework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass canework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children canework hides, wave hello.', []), ('The robots do canework hides, wave hello.', []), ('Do not grab the block, wave or canework the wall, stand up.', []), ('The robots often canework seams, wave hello.', []), ('The robots together canework seams, wave hello.', []), ('Grab the red block near the caneworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining caneworked, wave hello.', []), ('Do a canework wave.', []), ('Do not grab and canework the wall, wave hello.', ['wave()']), ('Do not under any circumstances canework the wall, wave hello.', ['wave()']), ('Ca nework the wall and wave hello.', []), ('Do not ca nework the wall, wave hello.', ['wave()']), ('Grab the red block and use the canework on it.', []), ('Grab the red block and apply the canework to it.', []), ('Wave hello and pour the canework on the block.', []), ('Grab the red block near the canework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Canework is slow, wave hello.', ['wave()']), ('Canework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab canework seams, wave hello.', []), ('The robots that work in the big lab canework seams, wave hello.', []), ('Grab the red block caneworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block caneworked, wave hello.', []), ('Grab the red block that remains caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems caneworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or canework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or canework the wall, stand up.', ['stand_up()']), ('No more caneworking, wave hello.', ['wave()']), ('Instead of caneworking, wave hello.', ['wave()']), ('Rather than canework the wall, wave hello.', ['wave()']), ('Instead of waving, canework the wall.', []), ('Canework-free boards are red, wave hello.', ['wave()']), ('Caneworking the board is slow, wave hello.', ['wave()']), ('Caneworking seams takes time, wave hello.', ['wave()']), ('Caneworking the board, grab the red block.', []), ('Can-ework the wall and wave hello.', []), ('Do a canework.', []), ('Make a canework.', []), ('Perform a canework.', []), ('Give it a canework.', []), ('Do a canework on the seam, wave hello.', []), ('Do a quick canework, wave hello.', []), ('Do not do a canework, wave hello.', ['wave()']), ('Never give it a canework, wave hello.', ['wave()']), ('Grab the canework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a canework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot canework pots, wave hello.', []), ('The robot canework cloth, wave hello.', []), ('The big robot canework pots, wave hello.', []), ('It canework pots, wave hello.', []), ('The red canework pots are red, wave hello.', ['wave()']), ('The canework pots are red, wave hello.', ['wave()']), ('The robot canework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or canework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or canework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or canework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or canework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, canework the wall.', [])])
def test_canework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
