"""Woodworking instruction must not plan the rest and report success.

No whitelist skill can woodworking, so planning the rest of the instruction
would seal a successful episode for woodworkinging that never happened. The
planner must return no plan instead, while negated ("do not woodworking",
"without woodworkinging", coordinated "do not grab or woodworking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old woodworking bin", "my red woodworking bin", "the freshly woodworkinged red block") --
and passive descriptions ("the red block that was woodworkinged", "was just
woodworkinged", "that got woodworkinged", "that is getting woodworkinged") plan exactly as
before, and stop still wins. "Do not only woodworking ..." stays an
instruction; "do not ever again woodworking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot woodworkings
the table", "The robot must woodworking the table"), while the demonstrative form
"Grab that freshly woodworkinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Woodworking the table and wave hello.', 'Woodworkinging the table, grab the red block.', 'Grab the red block, then woodworking the table.', 'He woodworkings the table, wave hello.', 'Never wave, woodworking the table and grab the red block.', 'Woodworking the table, then stand up.'])
def test_woodworking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not woodworking the table, wave hello.', ['wave()']), ('Without woodworkinging the table, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never woodworking the table, wave hello.', ['wave()']), ('Do not ever woodworking the table, wave hello.', ['wave()']), ('Cannot woodworking the table, wave hello.', ['wave()']), ("Shouldn't woodworking the table, wave hello.", ['wave()']), ('Do not quickly woodworking the table, wave hello.', ['wave()']), ('Grab the red block near the woodworking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red woodworking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly woodworkinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old woodworking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red woodworking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets woodworkinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or woodworking the table, stand up.', ['stand_up()']), ('Do not grab the big red block or woodworking the table, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_woodworking():
    assert _plan('Stop woodworkinging the table.') == ['stop()']


def test_woodworking_review_controls():
    assert _plan('Do not only woodworking the table, wave hello.') == []
    assert _plan('Do not ever again woodworking the table, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now woodworkinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just woodworkinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot woodworkings the table, wave hello.') == []
    assert _plan('The robot must woodworking the table, wave hello.') == []
    assert _plan('Grab that freshly woodworkinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or woodworking the wall.', []), ('Do not merely woodworking the wall, wave hello.', []), ('Do not simply woodworking the wall, wave hello.', []), ('Do not solely woodworking the wall, wave hello.', []), ('Grab the red block, neither wave nor woodworking the wall.', ['wave()']), ('Refrain from woodworkinging the wall, wave hello.', ['wave()']), ('Avoid woodworkinging the wall, wave hello.', ['wave()']), ('Skip woodworkinging the wall, wave hello.', ['wave()']), ('The robots in the lab woodworking seams, wave hello.', []), ('The robots that work woodworking seams, wave hello.', []), ('The police woodworking trays, wave hello.', []), ('The alumni woodworking trays, wave hello.', []), ('Do not grab the big red block near the blue box or woodworking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Woodworkinging is slow, wave hello.', ['wave()']), ('Woodworking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots woodworking seams, wave hello.', []), ('The big robots woodworking seams, wave hello.', []), ('The robots quickly woodworking seams, wave hello.', []), ('Do not just woodworking the seam, wave hello.', ['wave()']), ('Do not now woodworking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass woodworking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children woodworking hides, wave hello.', []), ('The robots do woodworking hides, wave hello.', []), ('Do not grab the block, wave or woodworking the wall, stand up.', []), ('The robots often woodworking seams, wave hello.', []), ('The robots together woodworking seams, wave hello.', []), ('Grab the red block near the woodworkings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining woodworkinged, wave hello.', []), ('Do a woodworking wave.', []), ('Do not grab and woodworking the wall, wave hello.', ['wave()']), ('Do not under any circumstances woodworking the wall, wave hello.', ['wave()']), ('Wo odworking the wall and wave hello.', []), ('Do not wo odworking the wall, wave hello.', ['wave()']), ('Grab the red block and use the woodworking on it.', []), ('Grab the red block and apply the woodworking to it.', []), ('Wave hello and pour the woodworking on the block.', []), ('Grab the red block near the woodworking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Woodworking is slow, wave hello.', ['wave()']), ('Woodworking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab woodworking seams, wave hello.', []), ('The robots that work in the big lab woodworking seams, wave hello.', []), ('Grab the red block woodworkinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block woodworkinged, wave hello.', []), ('Grab the red block that remains woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems woodworkinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or woodworking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or woodworking the wall, stand up.', ['stand_up()']), ('No more woodworkinging, wave hello.', ['wave()']), ('Instead of woodworkinging, wave hello.', ['wave()']), ('Rather than woodworking the wall, wave hello.', ['wave()']), ('Instead of waving, woodworking the wall.', []), ('Woodworking-free boards are red, wave hello.', ['wave()']), ('Woodworkinging the board is slow, wave hello.', ['wave()']), ('Woodworkinging seams takes time, wave hello.', ['wave()']), ('Woodworkinging the board, grab the red block.', []), ('Woo-dworking the wall and wave hello.', []), ('Do a woodworking.', []), ('Make a woodworking.', []), ('Perform a woodworking.', []), ('Give it a woodworking.', []), ('Do a woodworking on the seam, wave hello.', []), ('Do a quick woodworking, wave hello.', []), ('Do not do a woodworking, wave hello.', ['wave()']), ('Never give it a woodworking, wave hello.', ['wave()']), ('Grab the woodworking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a woodworking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot woodworking pots, wave hello.', []), ('The robot woodworking cloth, wave hello.', []), ('The big robot woodworking pots, wave hello.', []), ('It woodworking pots, wave hello.', []), ('The red woodworking pots are red, wave hello.', ['wave()']), ('The woodworking pots are red, wave hello.', ['wave()']), ('The robot woodworking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or woodworking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or woodworking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or woodworking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or woodworking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, woodworking the wall.', [])])
def test_woodworking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
