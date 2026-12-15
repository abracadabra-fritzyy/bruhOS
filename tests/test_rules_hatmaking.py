"""Hatmaking instruction must not plan the rest and report success.

No whitelist skill can hatmaking, so planning the rest of the instruction
would seal a successful episode for hatmakinging that never happened. The
planner must return no plan instead, while negated ("do not hatmaking",
"without hatmakinging", coordinated "do not grab or hatmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old hatmaking bin", "my red hatmaking bin", "the freshly hatmakinged red block") --
and passive descriptions ("the red block that was hatmakinged", "was just
hatmakinged", "that got hatmakinged", "that is getting hatmakinged") plan exactly as
before, and stop still wins. "Do not only hatmaking ..." stays an
instruction; "do not ever again hatmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot hatmakings
the hat", "The robot must hatmaking the hat"), while the demonstrative form
"Grab that freshly hatmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Hatmaking the hat and wave hello.', 'Hatmakinging the hat, grab the red block.', 'Grab the red block, then hatmaking the hat.', 'He hatmakings the hat, wave hello.', 'Never wave, hatmaking the hat and grab the red block.', 'Hatmaking the hat, then stand up.'])
def test_hatmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not hatmaking the hat, wave hello.', ['wave()']), ('Without hatmakinging the hat, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never hatmaking the hat, wave hello.', ['wave()']), ('Do not ever hatmaking the hat, wave hello.', ['wave()']), ('Cannot hatmaking the hat, wave hello.', ['wave()']), ("Shouldn't hatmaking the hat, wave hello.", ['wave()']), ('Do not quickly hatmaking the hat, wave hello.', ['wave()']), ('Grab the red block near the hatmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red hatmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly hatmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old hatmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red hatmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets hatmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or hatmaking the hat, stand up.', ['stand_up()']), ('Do not grab the big red block or hatmaking the hat, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_hatmaking():
    assert _plan('Stop hatmakinging the hat.') == ['stop()']


def test_hatmaking_review_controls():
    assert _plan('Do not only hatmaking the hat, wave hello.') == []
    assert _plan('Do not ever again hatmaking the hat, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now hatmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just hatmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot hatmakings the hat, wave hello.') == []
    assert _plan('The robot must hatmaking the hat, wave hello.') == []
    assert _plan('Grab that freshly hatmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or hatmaking the wall.', []), ('Do not merely hatmaking the wall, wave hello.', []), ('Do not simply hatmaking the wall, wave hello.', []), ('Do not solely hatmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor hatmaking the wall.', ['wave()']), ('Refrain from hatmakinging the wall, wave hello.', ['wave()']), ('Avoid hatmakinging the wall, wave hello.', ['wave()']), ('Skip hatmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab hatmaking seams, wave hello.', []), ('The robots that work hatmaking seams, wave hello.', []), ('The police hatmaking trays, wave hello.', []), ('The alumni hatmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or hatmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Hatmakinging is slow, wave hello.', ['wave()']), ('Hatmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots hatmaking seams, wave hello.', []), ('The big robots hatmaking seams, wave hello.', []), ('The robots quickly hatmaking seams, wave hello.', []), ('Do not just hatmaking the seam, wave hello.', ['wave()']), ('Do not now hatmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass hatmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children hatmaking hides, wave hello.', []), ('The robots do hatmaking hides, wave hello.', []), ('Do not grab the block, wave or hatmaking the wall, stand up.', []), ('The robots often hatmaking seams, wave hello.', []), ('The robots together hatmaking seams, wave hello.', []), ('Grab the red block near the hatmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining hatmakinged, wave hello.', []), ('Do a hatmaking wave.', []), ('Do not grab and hatmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances hatmaking the wall, wave hello.', ['wave()']), ('Ha tmaking the wall and wave hello.', []), ('Do not ha tmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the hatmaking on it.', []), ('Grab the red block and apply the hatmaking to it.', []), ('Wave hello and pour the hatmaking on the block.', []), ('Grab the red block near the hatmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Hatmaking is slow, wave hello.', ['wave()']), ('Hatmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab hatmaking seams, wave hello.', []), ('The robots that work in the big lab hatmaking seams, wave hello.', []), ('Grab the red block hatmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block hatmakinged, wave hello.', []), ('Grab the red block that remains hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems hatmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or hatmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or hatmaking the wall, stand up.', ['stand_up()']), ('No more hatmakinging, wave hello.', ['wave()']), ('Instead of hatmakinging, wave hello.', ['wave()']), ('Rather than hatmaking the wall, wave hello.', ['wave()']), ('Instead of waving, hatmaking the wall.', []), ('Hatmaking-free boards are red, wave hello.', ['wave()']), ('Hatmakinging the board is slow, wave hello.', ['wave()']), ('Hatmakinging seams takes time, wave hello.', ['wave()']), ('Hatmakinging the board, grab the red block.', []), ('Hat-making the wall and wave hello.', []), ('Do a hatmaking.', []), ('Make a hatmaking.', []), ('Perform a hatmaking.', []), ('Give it a hatmaking.', []), ('Do a hatmaking on the seam, wave hello.', []), ('Do a quick hatmaking, wave hello.', []), ('Do not do a hatmaking, wave hello.', ['wave()']), ('Never give it a hatmaking, wave hello.', ['wave()']), ('Grab the hatmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a hatmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot hatmaking pots, wave hello.', []), ('The robot hatmaking cloth, wave hello.', []), ('The big robot hatmaking pots, wave hello.', []), ('It hatmaking pots, wave hello.', []), ('The red hatmaking pots are red, wave hello.', ['wave()']), ('The hatmaking pots are red, wave hello.', ['wave()']), ('The robot hatmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or hatmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or hatmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or hatmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or hatmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, hatmaking the wall.', [])])
def test_hatmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
