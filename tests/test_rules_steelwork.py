"""Steelwork instruction must not plan the rest and report success.

No whitelist skill can steelwork, so planning the rest of the instruction
would seal a successful episode for steelworking that never happened. The
planner must return no plan instead, while negated ("do not steelwork",
"without steelworking", coordinated "do not grab or steelwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old steelwork bin", "my red steelwork bin", "the freshly steelworked red block") --
and passive descriptions ("the red block that was steelworked", "was just
steelworked", "that got steelworked", "that is getting steelworked") plan exactly as
before, and stop still wins. "Do not only steelwork ..." stays an
instruction; "do not ever again steelwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot steelworks
the girder", "The robot must steelwork the girder"), while the demonstrative form
"Grab that freshly steelworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Steelwork the girder and wave hello.', 'Steelworking the girder, grab the red block.', 'Grab the red block, then steelwork the girder.', 'He steelworks the girder, wave hello.', 'Never wave, steelwork the girder and grab the red block.', 'Steelwork the girder, then stand up.'])
def test_steelwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not steelwork the girder, wave hello.', ['wave()']), ('Without steelworking the girder, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never steelwork the girder, wave hello.', ['wave()']), ('Do not ever steelwork the girder, wave hello.', ['wave()']), ('Cannot steelwork the girder, wave hello.', ['wave()']), ("Shouldn't steelwork the girder, wave hello.", ['wave()']), ('Do not quickly steelwork the girder, wave hello.', ['wave()']), ('Grab the red block near the steelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red steelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly steelworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old steelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red steelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets steelworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or steelwork the girder, stand up.', ['stand_up()']), ('Do not grab the big red block or steelwork the girder, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_steelwork():
    assert _plan('Stop steelworking the girder.') == ['stop()']


def test_steelwork_review_controls():
    assert _plan('Do not only steelwork the girder, wave hello.') == []
    assert _plan('Do not ever again steelwork the girder, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now steelworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just steelworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot steelworks the girder, wave hello.') == []
    assert _plan('The robot must steelwork the girder, wave hello.') == []
    assert _plan('Grab that freshly steelworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or steelwork the wall.', []), ('Do not merely steelwork the wall, wave hello.', []), ('Do not simply steelwork the wall, wave hello.', []), ('Do not solely steelwork the wall, wave hello.', []), ('Grab the red block, neither wave nor steelwork the wall.', ['wave()']), ('Refrain from steelworking the wall, wave hello.', ['wave()']), ('Avoid steelworking the wall, wave hello.', ['wave()']), ('Skip steelworking the wall, wave hello.', ['wave()']), ('The robots in the lab steelwork seams, wave hello.', []), ('The robots that work steelwork seams, wave hello.', []), ('The police steelwork trays, wave hello.', []), ('The alumni steelwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or steelwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Steelworking is slow, wave hello.', ['wave()']), ('Steelwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots steelwork seams, wave hello.', []), ('The big robots steelwork seams, wave hello.', []), ('The robots quickly steelwork seams, wave hello.', []), ('Do not just steelwork the seam, wave hello.', ['wave()']), ('Do not now steelwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass steelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children steelwork hides, wave hello.', []), ('The robots do steelwork hides, wave hello.', []), ('Do not grab the block, wave or steelwork the wall, stand up.', []), ('The robots often steelwork seams, wave hello.', []), ('The robots together steelwork seams, wave hello.', []), ('Grab the red block near the steelworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining steelworked, wave hello.', []), ('Do a steelwork wave.', []), ('Do not grab and steelwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances steelwork the wall, wave hello.', ['wave()']), ('St eelwork the wall and wave hello.', []), ('Do not st eelwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the steelwork on it.', []), ('Grab the red block and apply the steelwork to it.', []), ('Wave hello and pour the steelwork on the block.', []), ('Grab the red block near the steelwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Steelwork is slow, wave hello.', ['wave()']), ('Steelwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab steelwork seams, wave hello.', []), ('The robots that work in the big lab steelwork seams, wave hello.', []), ('Grab the red block steelworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block steelworked, wave hello.', []), ('Grab the red block that remains steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems steelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or steelwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or steelwork the wall, stand up.', ['stand_up()']), ('No more steelworking, wave hello.', ['wave()']), ('Instead of steelworking, wave hello.', ['wave()']), ('Rather than steelwork the wall, wave hello.', ['wave()']), ('Instead of waving, steelwork the wall.', []), ('Steelwork-free boards are red, wave hello.', ['wave()']), ('Steelworking the board is slow, wave hello.', ['wave()']), ('Steelworking seams takes time, wave hello.', ['wave()']), ('Steelworking the board, grab the red block.', []), ('Ste-elwork the wall and wave hello.', []), ('Do a steelwork.', []), ('Make a steelwork.', []), ('Perform a steelwork.', []), ('Give it a steelwork.', []), ('Do a steelwork on the seam, wave hello.', []), ('Do a quick steelwork, wave hello.', []), ('Do not do a steelwork, wave hello.', ['wave()']), ('Never give it a steelwork, wave hello.', ['wave()']), ('Grab the steelwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a steelwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot steelwork pots, wave hello.', []), ('The robot steelwork cloth, wave hello.', []), ('The big robot steelwork pots, wave hello.', []), ('It steelwork pots, wave hello.', []), ('The red steelwork pots are red, wave hello.', ['wave()']), ('The steelwork pots are red, wave hello.', ['wave()']), ('The robot steelwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or steelwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or steelwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or steelwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or steelwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, steelwork the wall.', [])])
def test_steelwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
