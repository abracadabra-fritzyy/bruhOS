"""Featherwork instruction must not plan the rest and report success.

No whitelist skill can featherwork, so planning the rest of the instruction
would seal a successful episode for featherworking that never happened. The
planner must return no plan instead, while negated ("do not featherwork",
"without featherworking", coordinated "do not grab or featherwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old featherwork bin", "my red featherwork bin", "the freshly featherworked red block") --
and passive descriptions ("the red block that was featherworked", "was just
featherworked", "that got featherworked", "that is getting featherworked") plan exactly as
before, and stop still wins. "Do not only featherwork ..." stays an
instruction; "do not ever again featherwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot featherworks
the headdress", "The robot must featherwork the headdress"), while the demonstrative form
"Grab that freshly featherworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Featherwork the headdress and wave hello.', 'Featherworking the headdress, grab the red block.', 'Grab the red block, then featherwork the headdress.', 'He featherworks the headdress, wave hello.', 'Never wave, featherwork the headdress and grab the red block.', 'Featherwork the headdress, then stand up.'])
def test_featherwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not featherwork the headdress, wave hello.', ['wave()']), ('Without featherworking the headdress, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never featherwork the headdress, wave hello.', ['wave()']), ('Do not ever featherwork the headdress, wave hello.', ['wave()']), ('Cannot featherwork the headdress, wave hello.', ['wave()']), ("Shouldn't featherwork the headdress, wave hello.", ['wave()']), ('Do not quickly featherwork the headdress, wave hello.', ['wave()']), ('Grab the red block near the featherwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red featherwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly featherworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old featherwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red featherwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets featherworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or featherwork the headdress, stand up.', ['stand_up()']), ('Do not grab the big red block or featherwork the headdress, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_featherwork():
    assert _plan('Stop featherworking the headdress.') == ['stop()']


def test_featherwork_review_controls():
    assert _plan('Do not only featherwork the headdress, wave hello.') == []
    assert _plan('Do not ever again featherwork the headdress, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now featherworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just featherworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot featherworks the headdress, wave hello.') == []
    assert _plan('The robot must featherwork the headdress, wave hello.') == []
    assert _plan('Grab that freshly featherworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or featherwork the wall.', []), ('Do not merely featherwork the wall, wave hello.', []), ('Do not simply featherwork the wall, wave hello.', []), ('Do not solely featherwork the wall, wave hello.', []), ('Grab the red block, neither wave nor featherwork the wall.', ['wave()']), ('Refrain from featherworking the wall, wave hello.', ['wave()']), ('Avoid featherworking the wall, wave hello.', ['wave()']), ('Skip featherworking the wall, wave hello.', ['wave()']), ('The robots in the lab featherwork seams, wave hello.', []), ('The robots that work featherwork seams, wave hello.', []), ('The police featherwork trays, wave hello.', []), ('The alumni featherwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or featherwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Featherworking is slow, wave hello.', ['wave()']), ('Featherwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots featherwork seams, wave hello.', []), ('The big robots featherwork seams, wave hello.', []), ('The robots quickly featherwork seams, wave hello.', []), ('Do not just featherwork the seam, wave hello.', ['wave()']), ('Do not now featherwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass featherwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children featherwork hides, wave hello.', []), ('The robots do featherwork hides, wave hello.', []), ('Do not grab the block, wave or featherwork the wall, stand up.', []), ('The robots often featherwork seams, wave hello.', []), ('The robots together featherwork seams, wave hello.', []), ('Grab the red block near the featherworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining featherworked, wave hello.', []), ('Do a featherwork wave.', []), ('Do not grab and featherwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances featherwork the wall, wave hello.', ['wave()']), ('Fe atherwork the wall and wave hello.', []), ('Do not fe atherwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the featherwork on it.', []), ('Grab the red block and apply the featherwork to it.', []), ('Wave hello and pour the featherwork on the block.', []), ('Grab the red block near the featherwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Featherwork is slow, wave hello.', ['wave()']), ('Featherwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab featherwork seams, wave hello.', []), ('The robots that work in the big lab featherwork seams, wave hello.', []), ('Grab the red block featherworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block featherworked, wave hello.', []), ('Grab the red block that remains featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems featherworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or featherwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or featherwork the wall, stand up.', ['stand_up()']), ('No more featherworking, wave hello.', ['wave()']), ('Instead of featherworking, wave hello.', ['wave()']), ('Rather than featherwork the wall, wave hello.', ['wave()']), ('Instead of waving, featherwork the wall.', []), ('Featherwork-free boards are red, wave hello.', ['wave()']), ('Featherworking the board is slow, wave hello.', ['wave()']), ('Featherworking seams takes time, wave hello.', ['wave()']), ('Featherworking the board, grab the red block.', []), ('Fea-therwork the wall and wave hello.', []), ('Do a featherwork.', []), ('Make a featherwork.', []), ('Perform a featherwork.', []), ('Give it a featherwork.', []), ('Do a featherwork on the seam, wave hello.', []), ('Do a quick featherwork, wave hello.', []), ('Do not do a featherwork, wave hello.', ['wave()']), ('Never give it a featherwork, wave hello.', ['wave()']), ('Grab the featherwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a featherwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot featherwork pots, wave hello.', []), ('The robot featherwork cloth, wave hello.', []), ('The big robot featherwork pots, wave hello.', []), ('It featherwork pots, wave hello.', []), ('The red featherwork pots are red, wave hello.', ['wave()']), ('The featherwork pots are red, wave hello.', ['wave()']), ('The robot featherwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or featherwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or featherwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or featherwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or featherwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, featherwork the wall.', [])])
def test_featherwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
