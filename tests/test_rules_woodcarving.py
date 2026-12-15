"""Woodcarving instruction must not plan the rest and report success.

No whitelist skill can woodcarving, so planning the rest of the instruction
would seal a successful episode for woodcarvinging that never happened. The
planner must return no plan instead, while negated ("do not woodcarving",
"without woodcarvinging", coordinated "do not grab or woodcarving"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old woodcarving bin", "my red woodcarving bin", "the freshly woodcarvinged red block") --
and passive descriptions ("the red block that was woodcarvinged", "was just
woodcarvinged", "that got woodcarvinged", "that is getting woodcarvinged") plan exactly as
before, and stop still wins. "Do not only woodcarving ..." stays an
instruction; "do not ever again woodcarving ..." does not. The noun
exemption never covers a subject verb phrase ("The robot woodcarvings
the mask", "The robot must woodcarving the mask"), while the demonstrative form
"Grab that freshly woodcarvinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Woodcarving the mask and wave hello.', 'Woodcarvinging the mask, grab the red block.', 'Grab the red block, then woodcarving the mask.', 'He woodcarvings the mask, wave hello.', 'Never wave, woodcarving the mask and grab the red block.', 'Woodcarving the mask, then stand up.'])
def test_woodcarving_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not woodcarving the mask, wave hello.', ['wave()']), ('Without woodcarvinging the mask, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never woodcarving the mask, wave hello.', ['wave()']), ('Do not ever woodcarving the mask, wave hello.', ['wave()']), ('Cannot woodcarving the mask, wave hello.', ['wave()']), ("Shouldn't woodcarving the mask, wave hello.", ['wave()']), ('Do not quickly woodcarving the mask, wave hello.', ['wave()']), ('Grab the red block near the woodcarving bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red woodcarving bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly woodcarvinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old woodcarving bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red woodcarving bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets woodcarvinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or woodcarving the mask, stand up.', ['stand_up()']), ('Do not grab the big red block or woodcarving the mask, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_woodcarving():
    assert _plan('Stop woodcarvinging the mask.') == ['stop()']


def test_woodcarving_review_controls():
    assert _plan('Do not only woodcarving the mask, wave hello.') == []
    assert _plan('Do not ever again woodcarving the mask, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now woodcarvinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just woodcarvinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot woodcarvings the mask, wave hello.') == []
    assert _plan('The robot must woodcarving the mask, wave hello.') == []
    assert _plan('Grab that freshly woodcarvinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or woodcarving the wall.', []), ('Do not merely woodcarving the wall, wave hello.', []), ('Do not simply woodcarving the wall, wave hello.', []), ('Do not solely woodcarving the wall, wave hello.', []), ('Grab the red block, neither wave nor woodcarving the wall.', ['wave()']), ('Refrain from woodcarvinging the wall, wave hello.', ['wave()']), ('Avoid woodcarvinging the wall, wave hello.', ['wave()']), ('Skip woodcarvinging the wall, wave hello.', ['wave()']), ('The robots in the lab woodcarving seams, wave hello.', []), ('The robots that work woodcarving seams, wave hello.', []), ('The police woodcarving trays, wave hello.', []), ('The alumni woodcarving trays, wave hello.', []), ('Do not grab the big red block near the blue box or woodcarving the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Woodcarvinging is slow, wave hello.', ['wave()']), ('Woodcarving bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots woodcarving seams, wave hello.', []), ('The big robots woodcarving seams, wave hello.', []), ('The robots quickly woodcarving seams, wave hello.', []), ('Do not just woodcarving the seam, wave hello.', ['wave()']), ('Do not now woodcarving the seam, wave hello.', ['wave()']), ('Grab the red block near the glass woodcarving bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children woodcarving hides, wave hello.', []), ('The robots do woodcarving hides, wave hello.', []), ('Do not grab the block, wave or woodcarving the wall, stand up.', []), ('The robots often woodcarving seams, wave hello.', []), ('The robots together woodcarving seams, wave hello.', []), ('Grab the red block near the woodcarvings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining woodcarvinged, wave hello.', []), ('Do a woodcarving wave.', []), ('Do not grab and woodcarving the wall, wave hello.', ['wave()']), ('Do not under any circumstances woodcarving the wall, wave hello.', ['wave()']), ('Wo odcarving the wall and wave hello.', []), ('Do not wo odcarving the wall, wave hello.', ['wave()']), ('Grab the red block and use the woodcarving on it.', []), ('Grab the red block and apply the woodcarving to it.', []), ('Wave hello and pour the woodcarving on the block.', []), ('Grab the red block near the woodcarving on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Woodcarving is slow, wave hello.', ['wave()']), ('Woodcarving coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab woodcarving seams, wave hello.', []), ('The robots that work in the big lab woodcarving seams, wave hello.', []), ('Grab the red block woodcarvinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block woodcarvinged, wave hello.', []), ('Grab the red block that remains woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems woodcarvinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or woodcarving the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or woodcarving the wall, stand up.', ['stand_up()']), ('No more woodcarvinging, wave hello.', ['wave()']), ('Instead of woodcarvinging, wave hello.', ['wave()']), ('Rather than woodcarving the wall, wave hello.', ['wave()']), ('Instead of waving, woodcarving the wall.', []), ('Woodcarving-free boards are red, wave hello.', ['wave()']), ('Woodcarvinging the board is slow, wave hello.', ['wave()']), ('Woodcarvinging seams takes time, wave hello.', ['wave()']), ('Woodcarvinging the board, grab the red block.', []), ('Woo-dcarving the wall and wave hello.', []), ('Do a woodcarving.', []), ('Make a woodcarving.', []), ('Perform a woodcarving.', []), ('Give it a woodcarving.', []), ('Do a woodcarving on the seam, wave hello.', []), ('Do a quick woodcarving, wave hello.', []), ('Do not do a woodcarving, wave hello.', ['wave()']), ('Never give it a woodcarving, wave hello.', ['wave()']), ('Grab the woodcarving bin.', ['walk_toward(target=box)', 'grab()']), ('Make a woodcarving bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot woodcarving pots, wave hello.', []), ('The robot woodcarving cloth, wave hello.', []), ('The big robot woodcarving pots, wave hello.', []), ('It woodcarving pots, wave hello.', []), ('The red woodcarving pots are red, wave hello.', ['wave()']), ('The woodcarving pots are red, wave hello.', ['wave()']), ('The robot woodcarving bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or woodcarving the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or woodcarving the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or woodcarving the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or woodcarving the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, woodcarving the wall.', [])])
def test_woodcarving_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
