"""Dressmaking instruction must not plan the rest and report success.

No whitelist skill can dressmaking, so planning the rest of the instruction
would seal a successful episode for dressmakinging that never happened. The
planner must return no plan instead, while negated ("do not dressmaking",
"without dressmakinging", coordinated "do not grab or dressmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old dressmaking bin", "my red dressmaking bin", "the freshly dressmakinged red block") --
and passive descriptions ("the red block that was dressmakinged", "was just
dressmakinged", "that got dressmakinged", "that is getting dressmakinged") plan exactly as
before, and stop still wins. "Do not only dressmaking ..." stays an
instruction; "do not ever again dressmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot dressmakings
the dress", "The robot must dressmaking the dress"), while the demonstrative form
"Grab that freshly dressmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Dressmaking the dress and wave hello.', 'Dressmakinging the dress, grab the red block.', 'Grab the red block, then dressmaking the dress.', 'He dressmakings the dress, wave hello.', 'Never wave, dressmaking the dress and grab the red block.', 'Dressmaking the dress, then stand up.'])
def test_dressmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not dressmaking the dress, wave hello.', ['wave()']), ('Without dressmakinging the dress, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never dressmaking the dress, wave hello.', ['wave()']), ('Do not ever dressmaking the dress, wave hello.', ['wave()']), ('Cannot dressmaking the dress, wave hello.', ['wave()']), ("Shouldn't dressmaking the dress, wave hello.", ['wave()']), ('Do not quickly dressmaking the dress, wave hello.', ['wave()']), ('Grab the red block near the dressmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red dressmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly dressmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old dressmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red dressmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets dressmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or dressmaking the dress, stand up.', ['stand_up()']), ('Do not grab the big red block or dressmaking the dress, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_dressmaking():
    assert _plan('Stop dressmakinging the dress.') == ['stop()']


def test_dressmaking_review_controls():
    assert _plan('Do not only dressmaking the dress, wave hello.') == []
    assert _plan('Do not ever again dressmaking the dress, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now dressmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just dressmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot dressmakings the dress, wave hello.') == []
    assert _plan('The robot must dressmaking the dress, wave hello.') == []
    assert _plan('Grab that freshly dressmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or dressmaking the wall.', []), ('Do not merely dressmaking the wall, wave hello.', []), ('Do not simply dressmaking the wall, wave hello.', []), ('Do not solely dressmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor dressmaking the wall.', ['wave()']), ('Refrain from dressmakinging the wall, wave hello.', ['wave()']), ('Avoid dressmakinging the wall, wave hello.', ['wave()']), ('Skip dressmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab dressmaking seams, wave hello.', []), ('The robots that work dressmaking seams, wave hello.', []), ('The police dressmaking trays, wave hello.', []), ('The alumni dressmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or dressmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Dressmakinging is slow, wave hello.', ['wave()']), ('Dressmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots dressmaking seams, wave hello.', []), ('The big robots dressmaking seams, wave hello.', []), ('The robots quickly dressmaking seams, wave hello.', []), ('Do not just dressmaking the seam, wave hello.', ['wave()']), ('Do not now dressmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass dressmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children dressmaking hides, wave hello.', []), ('The robots do dressmaking hides, wave hello.', []), ('Do not grab the block, wave or dressmaking the wall, stand up.', []), ('The robots often dressmaking seams, wave hello.', []), ('The robots together dressmaking seams, wave hello.', []), ('Grab the red block near the dressmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining dressmakinged, wave hello.', []), ('Do a dressmaking wave.', []), ('Do not grab and dressmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances dressmaking the wall, wave hello.', ['wave()']), ('Dr essmaking the wall and wave hello.', []), ('Do not dr essmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the dressmaking on it.', []), ('Grab the red block and apply the dressmaking to it.', []), ('Wave hello and pour the dressmaking on the block.', []), ('Grab the red block near the dressmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Dressmaking is slow, wave hello.', ['wave()']), ('Dressmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab dressmaking seams, wave hello.', []), ('The robots that work in the big lab dressmaking seams, wave hello.', []), ('Grab the red block dressmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block dressmakinged, wave hello.', []), ('Grab the red block that remains dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems dressmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or dressmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or dressmaking the wall, stand up.', ['stand_up()']), ('No more dressmakinging, wave hello.', ['wave()']), ('Instead of dressmakinging, wave hello.', ['wave()']), ('Rather than dressmaking the wall, wave hello.', ['wave()']), ('Instead of waving, dressmaking the wall.', []), ('Dressmaking-free boards are red, wave hello.', ['wave()']), ('Dressmakinging the board is slow, wave hello.', ['wave()']), ('Dressmakinging seams takes time, wave hello.', ['wave()']), ('Dressmakinging the board, grab the red block.', []), ('Dre-ssmaking the wall and wave hello.', []), ('Do a dressmaking.', []), ('Make a dressmaking.', []), ('Perform a dressmaking.', []), ('Give it a dressmaking.', []), ('Do a dressmaking on the seam, wave hello.', []), ('Do a quick dressmaking, wave hello.', []), ('Do not do a dressmaking, wave hello.', ['wave()']), ('Never give it a dressmaking, wave hello.', ['wave()']), ('Grab the dressmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a dressmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot dressmaking pots, wave hello.', []), ('The robot dressmaking cloth, wave hello.', []), ('The big robot dressmaking pots, wave hello.', []), ('It dressmaking pots, wave hello.', []), ('The red dressmaking pots are red, wave hello.', ['wave()']), ('The dressmaking pots are red, wave hello.', ['wave()']), ('The robot dressmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or dressmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or dressmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or dressmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or dressmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, dressmaking the wall.', [])])
def test_dressmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
