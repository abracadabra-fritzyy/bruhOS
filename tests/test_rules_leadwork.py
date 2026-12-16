"""Leadwork instruction must not plan the rest and report success.

No whitelist skill can leadwork, so planning the rest of the instruction
would seal a successful episode for leadworking that never happened. The
planner must return no plan instead, while negated ("do not leadwork",
"without leadworking", coordinated "do not grab or leadwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old leadwork bin", "my red leadwork bin", "the freshly leadworked red block") --
and passive descriptions ("the red block that was leadworked", "was just
leadworked", "that got leadworked", "that is getting leadworked") plan exactly as
before, and stop still wins. "Do not only leadwork ..." stays an
instruction; "do not ever again leadwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot leadworks
the gutter", "The robot must leadwork the gutter"), while the demonstrative form
"Grab that freshly leadworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Leadwork the gutter and wave hello.', 'Leadworking the gutter, grab the red block.', 'Grab the red block, then leadwork the gutter.', 'He leadworks the gutter, wave hello.', 'Never wave, leadwork the gutter and grab the red block.', 'Leadwork the gutter, then stand up.'])
def test_leadwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not leadwork the gutter, wave hello.', ['wave()']), ('Without leadworking the gutter, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never leadwork the gutter, wave hello.', ['wave()']), ('Do not ever leadwork the gutter, wave hello.', ['wave()']), ('Cannot leadwork the gutter, wave hello.', ['wave()']), ("Shouldn't leadwork the gutter, wave hello.", ['wave()']), ('Do not quickly leadwork the gutter, wave hello.', ['wave()']), ('Grab the red block near the leadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red leadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly leadworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old leadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red leadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets leadworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or leadwork the gutter, stand up.', ['stand_up()']), ('Do not grab the big red block or leadwork the gutter, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_leadwork():
    assert _plan('Stop leadworking the gutter.') == ['stop()']


def test_leadwork_review_controls():
    assert _plan('Do not only leadwork the gutter, wave hello.') == []
    assert _plan('Do not ever again leadwork the gutter, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now leadworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just leadworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot leadworks the gutter, wave hello.') == []
    assert _plan('The robot must leadwork the gutter, wave hello.') == []
    assert _plan('Grab that freshly leadworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or leadwork the wall.', []), ('Do not merely leadwork the wall, wave hello.', []), ('Do not simply leadwork the wall, wave hello.', []), ('Do not solely leadwork the wall, wave hello.', []), ('Grab the red block, neither wave nor leadwork the wall.', ['wave()']), ('Refrain from leadworking the wall, wave hello.', ['wave()']), ('Avoid leadworking the wall, wave hello.', ['wave()']), ('Skip leadworking the wall, wave hello.', ['wave()']), ('The robots in the lab leadwork seams, wave hello.', []), ('The robots that work leadwork seams, wave hello.', []), ('The police leadwork trays, wave hello.', []), ('The alumni leadwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or leadwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Leadworking is slow, wave hello.', ['wave()']), ('Leadwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots leadwork seams, wave hello.', []), ('The big robots leadwork seams, wave hello.', []), ('The robots quickly leadwork seams, wave hello.', []), ('Do not just leadwork the seam, wave hello.', ['wave()']), ('Do not now leadwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass leadwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children leadwork hides, wave hello.', []), ('The robots do leadwork hides, wave hello.', []), ('Do not grab the block, wave or leadwork the wall, stand up.', []), ('The robots often leadwork seams, wave hello.', []), ('The robots together leadwork seams, wave hello.', []), ('Grab the red block near the leadworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining leadworked, wave hello.', []), ('Do a leadwork wave.', []), ('Do not grab and leadwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances leadwork the wall, wave hello.', ['wave()']), ('Le adwork the wall and wave hello.', []), ('Do not le adwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the leadwork on it.', []), ('Grab the red block and apply the leadwork to it.', []), ('Wave hello and pour the leadwork on the block.', []), ('Grab the red block near the leadwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Leadwork is slow, wave hello.', ['wave()']), ('Leadwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab leadwork seams, wave hello.', []), ('The robots that work in the big lab leadwork seams, wave hello.', []), ('Grab the red block leadworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block leadworked, wave hello.', []), ('Grab the red block that remains leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems leadworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or leadwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or leadwork the wall, stand up.', ['stand_up()']), ('No more leadworking, wave hello.', ['wave()']), ('Instead of leadworking, wave hello.', ['wave()']), ('Rather than leadwork the wall, wave hello.', ['wave()']), ('Instead of waving, leadwork the wall.', []), ('Leadwork-free boards are red, wave hello.', ['wave()']), ('Leadworking the board is slow, wave hello.', ['wave()']), ('Leadworking seams takes time, wave hello.', ['wave()']), ('Leadworking the board, grab the red block.', []), ('Lea-dwork the wall and wave hello.', []), ('Do a leadwork.', []), ('Make a leadwork.', []), ('Perform a leadwork.', []), ('Give it a leadwork.', []), ('Do a leadwork on the seam, wave hello.', []), ('Do a quick leadwork, wave hello.', []), ('Do not do a leadwork, wave hello.', ['wave()']), ('Never give it a leadwork, wave hello.', ['wave()']), ('Grab the leadwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a leadwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot leadwork pots, wave hello.', []), ('The robot leadwork cloth, wave hello.', []), ('The big robot leadwork pots, wave hello.', []), ('It leadwork pots, wave hello.', []), ('The red leadwork pots are red, wave hello.', ['wave()']), ('The leadwork pots are red, wave hello.', ['wave()']), ('The robot leadwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or leadwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or leadwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or leadwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or leadwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, leadwork the wall.', [])])
def test_leadwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
