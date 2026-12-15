"""Leadlight instruction must not plan the rest and report success.

No whitelist skill can leadlight, so planning the rest of the instruction
would seal a successful episode for leadlighting that never happened. The
planner must return no plan instead, while negated ("do not leadlight",
"without leadlighting", coordinated "do not grab or leadlight"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old leadlight bin", "my red leadlight bin", "the freshly leadlighted red block") --
and passive descriptions ("the red block that was leadlighted", "was just
leadlighted", "that got leadlighted", "that is getting leadlighted") plan exactly as
before, and stop still wins. "Do not only leadlight ..." stays an
instruction; "do not ever again leadlight ..." does not. The noun
exemption never covers a subject verb phrase ("The robot leadlights
the panel", "The robot must leadlight the panel"), while the demonstrative form
"Grab that freshly leadlighted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Leadlight the panel and wave hello.', 'Leadlighting the panel, grab the red block.', 'Grab the red block, then leadlight the panel.', 'He leadlights the panel, wave hello.', 'Never wave, leadlight the panel and grab the red block.', 'Leadlight the panel, then stand up.'])
def test_leadlight_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not leadlight the panel, wave hello.', ['wave()']), ('Without leadlighting the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never leadlight the panel, wave hello.', ['wave()']), ('Do not ever leadlight the panel, wave hello.', ['wave()']), ('Cannot leadlight the panel, wave hello.', ['wave()']), ("Shouldn't leadlight the panel, wave hello.", ['wave()']), ('Do not quickly leadlight the panel, wave hello.', ['wave()']), ('Grab the red block near the leadlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red leadlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly leadlighted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old leadlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red leadlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets leadlighted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or leadlight the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or leadlight the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_leadlight():
    assert _plan('Stop leadlighting the panel.') == ['stop()']


def test_leadlight_review_controls():
    assert _plan('Do not only leadlight the panel, wave hello.') == []
    assert _plan('Do not ever again leadlight the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now leadlighted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just leadlighted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot leadlights the panel, wave hello.') == []
    assert _plan('The robot must leadlight the panel, wave hello.') == []
    assert _plan('Grab that freshly leadlighted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or leadlight the wall.', []), ('Do not merely leadlight the wall, wave hello.', []), ('Do not simply leadlight the wall, wave hello.', []), ('Do not solely leadlight the wall, wave hello.', []), ('Grab the red block, neither wave nor leadlight the wall.', ['wave()']), ('Refrain from leadlighting the wall, wave hello.', ['wave()']), ('Avoid leadlighting the wall, wave hello.', ['wave()']), ('Skip leadlighting the wall, wave hello.', ['wave()']), ('The robots in the lab leadlight seams, wave hello.', []), ('The robots that work leadlight seams, wave hello.', []), ('The police leadlight trays, wave hello.', []), ('The alumni leadlight trays, wave hello.', []), ('Do not grab the big red block near the blue box or leadlight the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Leadlighting is slow, wave hello.', ['wave()']), ('Leadlight bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots leadlight seams, wave hello.', []), ('The big robots leadlight seams, wave hello.', []), ('The robots quickly leadlight seams, wave hello.', []), ('Do not just leadlight the seam, wave hello.', ['wave()']), ('Do not now leadlight the seam, wave hello.', ['wave()']), ('Grab the red block near the glass leadlight bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children leadlight hides, wave hello.', []), ('The robots do leadlight hides, wave hello.', []), ('Do not grab the block, wave or leadlight the wall, stand up.', []), ('The robots often leadlight seams, wave hello.', []), ('The robots together leadlight seams, wave hello.', []), ('Grab the red block near the leadlights.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining leadlighted, wave hello.', []), ('Do a leadlight wave.', []), ('Do not grab and leadlight the wall, wave hello.', ['wave()']), ('Do not under any circumstances leadlight the wall, wave hello.', ['wave()']), ('Le adlight the wall and wave hello.', []), ('Do not le adlight the wall, wave hello.', ['wave()']), ('Grab the red block and use the leadlight on it.', []), ('Grab the red block and apply the leadlight to it.', []), ('Wave hello and pour the leadlight on the block.', []), ('Grab the red block near the leadlight on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Leadlight is slow, wave hello.', ['wave()']), ('Leadlight coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab leadlight seams, wave hello.', []), ('The robots that work in the big lab leadlight seams, wave hello.', []), ('Grab the red block leadlighted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block leadlighted, wave hello.', []), ('Grab the red block that remains leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems leadlighted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or leadlight the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or leadlight the wall, stand up.', ['stand_up()']), ('No more leadlighting, wave hello.', ['wave()']), ('Instead of leadlighting, wave hello.', ['wave()']), ('Rather than leadlight the wall, wave hello.', ['wave()']), ('Instead of waving, leadlight the wall.', []), ('Leadlight-free boards are red, wave hello.', ['wave()']), ('Leadlighting the board is slow, wave hello.', ['wave()']), ('Leadlighting seams takes time, wave hello.', ['wave()']), ('Leadlighting the board, grab the red block.', []), ('Lea-dlight the wall and wave hello.', []), ('Do a leadlight.', []), ('Make a leadlight.', []), ('Perform a leadlight.', []), ('Give it a leadlight.', []), ('Do a leadlight on the seam, wave hello.', []), ('Do a quick leadlight, wave hello.', []), ('Do not do a leadlight, wave hello.', ['wave()']), ('Never give it a leadlight, wave hello.', ['wave()']), ('Grab the leadlight bin.', ['walk_toward(target=box)', 'grab()']), ('Make a leadlight bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot leadlight pots, wave hello.', []), ('The robot leadlight cloth, wave hello.', []), ('The big robot leadlight pots, wave hello.', []), ('It leadlight pots, wave hello.', []), ('The red leadlight pots are red, wave hello.', ['wave()']), ('The leadlight pots are red, wave hello.', ['wave()']), ('The robot leadlight bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or leadlight the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or leadlight the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or leadlight the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or leadlight the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, leadlight the wall.', [])])
def test_leadlight_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
