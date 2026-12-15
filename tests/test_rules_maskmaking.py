"""Maskmaking instruction must not plan the rest and report success.

No whitelist skill can maskmaking, so planning the rest of the instruction
would seal a successful episode for maskmakinging that never happened. The
planner must return no plan instead, while negated ("do not maskmaking",
"without maskmakinging", coordinated "do not grab or maskmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old maskmaking bin", "my red maskmaking bin", "the freshly maskmakinged red block") --
and passive descriptions ("the red block that was maskmakinged", "was just
maskmakinged", "that got maskmakinged", "that is getting maskmakinged") plan exactly as
before, and stop still wins. "Do not only maskmaking ..." stays an
instruction; "do not ever again maskmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot maskmakings
the costume", "The robot must maskmaking the costume"), while the demonstrative form
"Grab that freshly maskmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Maskmaking the costume and wave hello.', 'Maskmakinging the costume, grab the red block.', 'Grab the red block, then maskmaking the costume.', 'He maskmakings the costume, wave hello.', 'Never wave, maskmaking the costume and grab the red block.', 'Maskmaking the costume, then stand up.'])
def test_maskmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not maskmaking the costume, wave hello.', ['wave()']), ('Without maskmakinging the costume, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never maskmaking the costume, wave hello.', ['wave()']), ('Do not ever maskmaking the costume, wave hello.', ['wave()']), ('Cannot maskmaking the costume, wave hello.', ['wave()']), ("Shouldn't maskmaking the costume, wave hello.", ['wave()']), ('Do not quickly maskmaking the costume, wave hello.', ['wave()']), ('Grab the red block near the maskmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red maskmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly maskmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old maskmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red maskmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets maskmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or maskmaking the costume, stand up.', ['stand_up()']), ('Do not grab the big red block or maskmaking the costume, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_maskmaking():
    assert _plan('Stop maskmakinging the costume.') == ['stop()']


def test_maskmaking_review_controls():
    assert _plan('Do not only maskmaking the costume, wave hello.') == []
    assert _plan('Do not ever again maskmaking the costume, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now maskmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just maskmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot maskmakings the costume, wave hello.') == []
    assert _plan('The robot must maskmaking the costume, wave hello.') == []
    assert _plan('Grab that freshly maskmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or maskmaking the wall.', []), ('Do not merely maskmaking the wall, wave hello.', []), ('Do not simply maskmaking the wall, wave hello.', []), ('Do not solely maskmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor maskmaking the wall.', ['wave()']), ('Refrain from maskmakinging the wall, wave hello.', ['wave()']), ('Avoid maskmakinging the wall, wave hello.', ['wave()']), ('Skip maskmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab maskmaking seams, wave hello.', []), ('The robots that work maskmaking seams, wave hello.', []), ('The police maskmaking trays, wave hello.', []), ('The alumni maskmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or maskmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Maskmakinging is slow, wave hello.', ['wave()']), ('Maskmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots maskmaking seams, wave hello.', []), ('The big robots maskmaking seams, wave hello.', []), ('The robots quickly maskmaking seams, wave hello.', []), ('Do not just maskmaking the seam, wave hello.', ['wave()']), ('Do not now maskmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass maskmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children maskmaking hides, wave hello.', []), ('The robots do maskmaking hides, wave hello.', []), ('Do not grab the block, wave or maskmaking the wall, stand up.', []), ('The robots often maskmaking seams, wave hello.', []), ('The robots together maskmaking seams, wave hello.', []), ('Grab the red block near the maskmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining maskmakinged, wave hello.', []), ('Do a maskmaking wave.', []), ('Do not grab and maskmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances maskmaking the wall, wave hello.', ['wave()']), ('Ma skmaking the wall and wave hello.', []), ('Do not ma skmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the maskmaking on it.', []), ('Grab the red block and apply the maskmaking to it.', []), ('Wave hello and pour the maskmaking on the block.', []), ('Grab the red block near the maskmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Maskmaking is slow, wave hello.', ['wave()']), ('Maskmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab maskmaking seams, wave hello.', []), ('The robots that work in the big lab maskmaking seams, wave hello.', []), ('Grab the red block maskmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block maskmakinged, wave hello.', []), ('Grab the red block that remains maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems maskmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or maskmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or maskmaking the wall, stand up.', ['stand_up()']), ('No more maskmakinging, wave hello.', ['wave()']), ('Instead of maskmakinging, wave hello.', ['wave()']), ('Rather than maskmaking the wall, wave hello.', ['wave()']), ('Instead of waving, maskmaking the wall.', []), ('Maskmaking-free boards are red, wave hello.', ['wave()']), ('Maskmakinging the board is slow, wave hello.', ['wave()']), ('Maskmakinging seams takes time, wave hello.', ['wave()']), ('Maskmakinging the board, grab the red block.', []), ('Mas-kmaking the wall and wave hello.', []), ('Do a maskmaking.', []), ('Make a maskmaking.', []), ('Perform a maskmaking.', []), ('Give it a maskmaking.', []), ('Do a maskmaking on the seam, wave hello.', []), ('Do a quick maskmaking, wave hello.', []), ('Do not do a maskmaking, wave hello.', ['wave()']), ('Never give it a maskmaking, wave hello.', ['wave()']), ('Grab the maskmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a maskmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot maskmaking pots, wave hello.', []), ('The robot maskmaking cloth, wave hello.', []), ('The big robot maskmaking pots, wave hello.', []), ('It maskmaking pots, wave hello.', []), ('The red maskmaking pots are red, wave hello.', ['wave()']), ('The maskmaking pots are red, wave hello.', ['wave()']), ('The robot maskmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or maskmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or maskmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or maskmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or maskmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, maskmaking the wall.', [])])
def test_maskmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
