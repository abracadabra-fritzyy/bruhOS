"""Basketwork instruction must not plan the rest and report success.

No whitelist skill can basketwork, so planning the rest of the instruction
would seal a successful episode for basketworking that never happened. The
planner must return no plan instead, while negated ("do not basketwork",
"without basketworking", coordinated "do not grab or basketwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old basketwork bin", "my red basketwork bin", "the freshly basketworked red block") --
and passive descriptions ("the red block that was basketworked", "was just
basketworked", "that got basketworked", "that is getting basketworked") plan exactly as
before, and stop still wins. "Do not only basketwork ..." stays an
instruction; "do not ever again basketwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot basketworks
the cradle", "The robot must basketwork the cradle"), while the demonstrative form
"Grab that freshly basketworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Basketwork the cradle and wave hello.', 'Basketworking the cradle, grab the red block.', 'Grab the red block, then basketwork the cradle.', 'He basketworks the cradle, wave hello.', 'Never wave, basketwork the cradle and grab the red block.', 'Basketwork the cradle, then stand up.'])
def test_basketwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not basketwork the cradle, wave hello.', ['wave()']), ('Without basketworking the cradle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never basketwork the cradle, wave hello.', ['wave()']), ('Do not ever basketwork the cradle, wave hello.', ['wave()']), ('Cannot basketwork the cradle, wave hello.', ['wave()']), ("Shouldn't basketwork the cradle, wave hello.", ['wave()']), ('Do not quickly basketwork the cradle, wave hello.', ['wave()']), ('Grab the red block near the basketwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red basketwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly basketworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old basketwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red basketwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets basketworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or basketwork the cradle, stand up.', ['stand_up()']), ('Do not grab the big red block or basketwork the cradle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_basketwork():
    assert _plan('Stop basketworking the cradle.') == ['stop()']


def test_basketwork_review_controls():
    assert _plan('Do not only basketwork the cradle, wave hello.') == []
    assert _plan('Do not ever again basketwork the cradle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now basketworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just basketworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot basketworks the cradle, wave hello.') == []
    assert _plan('The robot must basketwork the cradle, wave hello.') == []
    assert _plan('Grab that freshly basketworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or basketwork the wall.', []), ('Do not merely basketwork the wall, wave hello.', []), ('Do not simply basketwork the wall, wave hello.', []), ('Do not solely basketwork the wall, wave hello.', []), ('Grab the red block, neither wave nor basketwork the wall.', ['wave()']), ('Refrain from basketworking the wall, wave hello.', ['wave()']), ('Avoid basketworking the wall, wave hello.', ['wave()']), ('Skip basketworking the wall, wave hello.', ['wave()']), ('The robots in the lab basketwork seams, wave hello.', []), ('The robots that work basketwork seams, wave hello.', []), ('The police basketwork trays, wave hello.', []), ('The alumni basketwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or basketwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Basketworking is slow, wave hello.', ['wave()']), ('Basketwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots basketwork seams, wave hello.', []), ('The big robots basketwork seams, wave hello.', []), ('The robots quickly basketwork seams, wave hello.', []), ('Do not just basketwork the seam, wave hello.', ['wave()']), ('Do not now basketwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass basketwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children basketwork hides, wave hello.', []), ('The robots do basketwork hides, wave hello.', []), ('Do not grab the block, wave or basketwork the wall, stand up.', []), ('The robots often basketwork seams, wave hello.', []), ('The robots together basketwork seams, wave hello.', []), ('Grab the red block near the basketworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining basketworked, wave hello.', []), ('Do a basketwork wave.', []), ('Do not grab and basketwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances basketwork the wall, wave hello.', ['wave()']), ('Ba sketwork the wall and wave hello.', []), ('Do not ba sketwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the basketwork on it.', []), ('Grab the red block and apply the basketwork to it.', []), ('Wave hello and pour the basketwork on the block.', []), ('Grab the red block near the basketwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Basketwork is slow, wave hello.', ['wave()']), ('Basketwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab basketwork seams, wave hello.', []), ('The robots that work in the big lab basketwork seams, wave hello.', []), ('Grab the red block basketworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block basketworked, wave hello.', []), ('Grab the red block that remains basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems basketworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or basketwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or basketwork the wall, stand up.', ['stand_up()']), ('No more basketworking, wave hello.', ['wave()']), ('Instead of basketworking, wave hello.', ['wave()']), ('Rather than basketwork the wall, wave hello.', ['wave()']), ('Instead of waving, basketwork the wall.', []), ('Basketwork-free boards are red, wave hello.', ['wave()']), ('Basketworking the board is slow, wave hello.', ['wave()']), ('Basketworking seams takes time, wave hello.', ['wave()']), ('Basketworking the board, grab the red block.', []), ('Bas-ketwork the wall and wave hello.', []), ('Do a basketwork.', []), ('Make a basketwork.', []), ('Perform a basketwork.', []), ('Give it a basketwork.', []), ('Do a basketwork on the seam, wave hello.', []), ('Do a quick basketwork, wave hello.', []), ('Do not do a basketwork, wave hello.', ['wave()']), ('Never give it a basketwork, wave hello.', ['wave()']), ('Grab the basketwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a basketwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot basketwork pots, wave hello.', []), ('The robot basketwork cloth, wave hello.', []), ('The big robot basketwork pots, wave hello.', []), ('It basketwork pots, wave hello.', []), ('The red basketwork pots are red, wave hello.', ['wave()']), ('The basketwork pots are red, wave hello.', ['wave()']), ('The robot basketwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or basketwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or basketwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or basketwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or basketwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, basketwork the wall.', [])])
def test_basketwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
