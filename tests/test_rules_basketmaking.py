"""Basketmaking instruction must not plan the rest and report success.

No whitelist skill can basketmaking, so planning the rest of the instruction
would seal a successful episode for basketmakinging that never happened. The
planner must return no plan instead, while negated ("do not basketmaking",
"without basketmakinging", coordinated "do not grab or basketmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old basketmaking bin", "my red basketmaking bin", "the freshly basketmakinged red block") --
and passive descriptions ("the red block that was basketmakinged", "was just
basketmakinged", "that got basketmakinged", "that is getting basketmakinged") plan exactly as
before, and stop still wins. "Do not only basketmaking ..." stays an
instruction; "do not ever again basketmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot basketmakings
the hamper", "The robot must basketmaking the hamper"), while the demonstrative form
"Grab that freshly basketmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Basketmaking the hamper and wave hello.', 'Basketmakinging the hamper, grab the red block.', 'Grab the red block, then basketmaking the hamper.', 'He basketmakings the hamper, wave hello.', 'Never wave, basketmaking the hamper and grab the red block.', 'Basketmaking the hamper, then stand up.'])
def test_basketmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not basketmaking the hamper, wave hello.', ['wave()']), ('Without basketmakinging the hamper, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never basketmaking the hamper, wave hello.', ['wave()']), ('Do not ever basketmaking the hamper, wave hello.', ['wave()']), ('Cannot basketmaking the hamper, wave hello.', ['wave()']), ("Shouldn't basketmaking the hamper, wave hello.", ['wave()']), ('Do not quickly basketmaking the hamper, wave hello.', ['wave()']), ('Grab the red block near the basketmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red basketmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly basketmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old basketmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red basketmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets basketmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or basketmaking the hamper, stand up.', ['stand_up()']), ('Do not grab the big red block or basketmaking the hamper, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_basketmaking():
    assert _plan('Stop basketmakinging the hamper.') == ['stop()']


def test_basketmaking_review_controls():
    assert _plan('Do not only basketmaking the hamper, wave hello.') == []
    assert _plan('Do not ever again basketmaking the hamper, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now basketmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just basketmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot basketmakings the hamper, wave hello.') == []
    assert _plan('The robot must basketmaking the hamper, wave hello.') == []
    assert _plan('Grab that freshly basketmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or basketmaking the wall.', []), ('Do not merely basketmaking the wall, wave hello.', []), ('Do not simply basketmaking the wall, wave hello.', []), ('Do not solely basketmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor basketmaking the wall.', ['wave()']), ('Refrain from basketmakinging the wall, wave hello.', ['wave()']), ('Avoid basketmakinging the wall, wave hello.', ['wave()']), ('Skip basketmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab basketmaking seams, wave hello.', []), ('The robots that work basketmaking seams, wave hello.', []), ('The police basketmaking trays, wave hello.', []), ('The alumni basketmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or basketmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Basketmakinging is slow, wave hello.', ['wave()']), ('Basketmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots basketmaking seams, wave hello.', []), ('The big robots basketmaking seams, wave hello.', []), ('The robots quickly basketmaking seams, wave hello.', []), ('Do not just basketmaking the seam, wave hello.', ['wave()']), ('Do not now basketmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass basketmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children basketmaking hides, wave hello.', []), ('The robots do basketmaking hides, wave hello.', []), ('Do not grab the block, wave or basketmaking the wall, stand up.', []), ('The robots often basketmaking seams, wave hello.', []), ('The robots together basketmaking seams, wave hello.', []), ('Grab the red block near the basketmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining basketmakinged, wave hello.', []), ('Do a basketmaking wave.', []), ('Do not grab and basketmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances basketmaking the wall, wave hello.', ['wave()']), ('Ba sketmaking the wall and wave hello.', []), ('Do not ba sketmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the basketmaking on it.', []), ('Grab the red block and apply the basketmaking to it.', []), ('Wave hello and pour the basketmaking on the block.', []), ('Grab the red block near the basketmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Basketmaking is slow, wave hello.', ['wave()']), ('Basketmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab basketmaking seams, wave hello.', []), ('The robots that work in the big lab basketmaking seams, wave hello.', []), ('Grab the red block basketmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block basketmakinged, wave hello.', []), ('Grab the red block that remains basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems basketmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or basketmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or basketmaking the wall, stand up.', ['stand_up()']), ('No more basketmakinging, wave hello.', ['wave()']), ('Instead of basketmakinging, wave hello.', ['wave()']), ('Rather than basketmaking the wall, wave hello.', ['wave()']), ('Instead of waving, basketmaking the wall.', []), ('Basketmaking-free boards are red, wave hello.', ['wave()']), ('Basketmakinging the board is slow, wave hello.', ['wave()']), ('Basketmakinging seams takes time, wave hello.', ['wave()']), ('Basketmakinging the board, grab the red block.', []), ('Bas-ketmaking the wall and wave hello.', []), ('Do a basketmaking.', []), ('Make a basketmaking.', []), ('Perform a basketmaking.', []), ('Give it a basketmaking.', []), ('Do a basketmaking on the seam, wave hello.', []), ('Do a quick basketmaking, wave hello.', []), ('Do not do a basketmaking, wave hello.', ['wave()']), ('Never give it a basketmaking, wave hello.', ['wave()']), ('Grab the basketmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a basketmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot basketmaking pots, wave hello.', []), ('The robot basketmaking cloth, wave hello.', []), ('The big robot basketmaking pots, wave hello.', []), ('It basketmaking pots, wave hello.', []), ('The red basketmaking pots are red, wave hello.', ['wave()']), ('The basketmaking pots are red, wave hello.', ['wave()']), ('The robot basketmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or basketmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or basketmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or basketmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or basketmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, basketmaking the wall.', [])])
def test_basketmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
