"""Woodturning instruction must not plan the rest and report success.

No whitelist skill can woodturning, so planning the rest of the instruction
would seal a successful episode for woodturninging that never happened. The
planner must return no plan instead, while negated ("do not woodturning",
"without woodturninging", coordinated "do not grab or woodturning"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old woodturning bin", "my red woodturning bin", "the freshly woodturninged red block") --
and passive descriptions ("the red block that was woodturninged", "was just
woodturninged", "that got woodturninged", "that is getting woodturninged") plan exactly as
before, and stop still wins. "Do not only woodturning ..." stays an
instruction; "do not ever again woodturning ..." does not. The noun
exemption never covers a subject verb phrase ("The robot woodturnings
the spindle", "The robot must woodturning the spindle"), while the demonstrative form
"Grab that freshly woodturninged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Woodturning the spindle and wave hello.', 'Woodturninging the spindle, grab the red block.', 'Grab the red block, then woodturning the spindle.', 'He woodturnings the spindle, wave hello.', 'Never wave, woodturning the spindle and grab the red block.', 'Woodturning the spindle, then stand up.'])
def test_woodturning_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not woodturning the spindle, wave hello.', ['wave()']), ('Without woodturninging the spindle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never woodturning the spindle, wave hello.', ['wave()']), ('Do not ever woodturning the spindle, wave hello.', ['wave()']), ('Cannot woodturning the spindle, wave hello.', ['wave()']), ("Shouldn't woodturning the spindle, wave hello.", ['wave()']), ('Do not quickly woodturning the spindle, wave hello.', ['wave()']), ('Grab the red block near the woodturning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red woodturning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly woodturninged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old woodturning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red woodturning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets woodturninged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or woodturning the spindle, stand up.', ['stand_up()']), ('Do not grab the big red block or woodturning the spindle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_woodturning():
    assert _plan('Stop woodturninging the spindle.') == ['stop()']


def test_woodturning_review_controls():
    assert _plan('Do not only woodturning the spindle, wave hello.') == []
    assert _plan('Do not ever again woodturning the spindle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now woodturninged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just woodturninged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot woodturnings the spindle, wave hello.') == []
    assert _plan('The robot must woodturning the spindle, wave hello.') == []
    assert _plan('Grab that freshly woodturninged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or woodturning the wall.', []), ('Do not merely woodturning the wall, wave hello.', []), ('Do not simply woodturning the wall, wave hello.', []), ('Do not solely woodturning the wall, wave hello.', []), ('Grab the red block, neither wave nor woodturning the wall.', ['wave()']), ('Refrain from woodturninging the wall, wave hello.', ['wave()']), ('Avoid woodturninging the wall, wave hello.', ['wave()']), ('Skip woodturninging the wall, wave hello.', ['wave()']), ('The robots in the lab woodturning seams, wave hello.', []), ('The robots that work woodturning seams, wave hello.', []), ('The police woodturning trays, wave hello.', []), ('The alumni woodturning trays, wave hello.', []), ('Do not grab the big red block near the blue box or woodturning the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Woodturninging is slow, wave hello.', ['wave()']), ('Woodturning bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots woodturning seams, wave hello.', []), ('The big robots woodturning seams, wave hello.', []), ('The robots quickly woodturning seams, wave hello.', []), ('Do not just woodturning the seam, wave hello.', ['wave()']), ('Do not now woodturning the seam, wave hello.', ['wave()']), ('Grab the red block near the glass woodturning bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children woodturning hides, wave hello.', []), ('The robots do woodturning hides, wave hello.', []), ('Do not grab the block, wave or woodturning the wall, stand up.', []), ('The robots often woodturning seams, wave hello.', []), ('The robots together woodturning seams, wave hello.', []), ('Grab the red block near the woodturnings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining woodturninged, wave hello.', []), ('Do a woodturning wave.', []), ('Do not grab and woodturning the wall, wave hello.', ['wave()']), ('Do not under any circumstances woodturning the wall, wave hello.', ['wave()']), ('Wo odturning the wall and wave hello.', []), ('Do not wo odturning the wall, wave hello.', ['wave()']), ('Grab the red block and use the woodturning on it.', []), ('Grab the red block and apply the woodturning to it.', []), ('Wave hello and pour the woodturning on the block.', []), ('Grab the red block near the woodturning on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Woodturning is slow, wave hello.', ['wave()']), ('Woodturning coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab woodturning seams, wave hello.', []), ('The robots that work in the big lab woodturning seams, wave hello.', []), ('Grab the red block woodturninged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block woodturninged, wave hello.', []), ('Grab the red block that remains woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems woodturninged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or woodturning the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or woodturning the wall, stand up.', ['stand_up()']), ('No more woodturninging, wave hello.', ['wave()']), ('Instead of woodturninging, wave hello.', ['wave()']), ('Rather than woodturning the wall, wave hello.', ['wave()']), ('Instead of waving, woodturning the wall.', []), ('Woodturning-free boards are red, wave hello.', ['wave()']), ('Woodturninging the board is slow, wave hello.', ['wave()']), ('Woodturninging seams takes time, wave hello.', ['wave()']), ('Woodturninging the board, grab the red block.', []), ('Woo-dturning the wall and wave hello.', []), ('Do a woodturning.', []), ('Make a woodturning.', []), ('Perform a woodturning.', []), ('Give it a woodturning.', []), ('Do a woodturning on the seam, wave hello.', []), ('Do a quick woodturning, wave hello.', []), ('Do not do a woodturning, wave hello.', ['wave()']), ('Never give it a woodturning, wave hello.', ['wave()']), ('Grab the woodturning bin.', ['walk_toward(target=box)', 'grab()']), ('Make a woodturning bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot woodturning pots, wave hello.', []), ('The robot woodturning cloth, wave hello.', []), ('The big robot woodturning pots, wave hello.', []), ('It woodturning pots, wave hello.', []), ('The red woodturning pots are red, wave hello.', ['wave()']), ('The woodturning pots are red, wave hello.', ['wave()']), ('The robot woodturning bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or woodturning the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or woodturning the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or woodturning the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or woodturning the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, woodturning the wall.', [])])
def test_woodturning_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
