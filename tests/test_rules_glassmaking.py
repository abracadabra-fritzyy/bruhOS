"""Glassmaking instruction must not plan the rest and report success.

No whitelist skill can glassmaking, so planning the rest of the instruction
would seal a successful episode for glassmakinging that never happened. The
planner must return no plan instead, while negated ("do not glassmaking",
"without glassmakinging", coordinated "do not grab or glassmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old glassmaking bin", "my red glassmaking bin", "the freshly glassmakinged red block") --
and passive descriptions ("the red block that was glassmakinged", "was just
glassmakinged", "that got glassmakinged", "that is getting glassmakinged") plan exactly as
before, and stop still wins. "Do not only glassmaking ..." stays an
instruction; "do not ever again glassmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot glassmakings
the bottle", "The robot must glassmaking the bottle"), while the demonstrative form
"Grab that freshly glassmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Glassmaking the bottle and wave hello.', 'Glassmakinging the bottle, grab the red block.', 'Grab the red block, then glassmaking the bottle.', 'He glassmakings the bottle, wave hello.', 'Never wave, glassmaking the bottle and grab the red block.', 'Glassmaking the bottle, then stand up.'])
def test_glassmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not glassmaking the bottle, wave hello.', ['wave()']), ('Without glassmakinging the bottle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never glassmaking the bottle, wave hello.', ['wave()']), ('Do not ever glassmaking the bottle, wave hello.', ['wave()']), ('Cannot glassmaking the bottle, wave hello.', ['wave()']), ("Shouldn't glassmaking the bottle, wave hello.", ['wave()']), ('Do not quickly glassmaking the bottle, wave hello.', ['wave()']), ('Grab the red block near the glassmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red glassmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly glassmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old glassmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red glassmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets glassmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or glassmaking the bottle, stand up.', ['stand_up()']), ('Do not grab the big red block or glassmaking the bottle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_glassmaking():
    assert _plan('Stop glassmakinging the bottle.') == ['stop()']


def test_glassmaking_review_controls():
    assert _plan('Do not only glassmaking the bottle, wave hello.') == []
    assert _plan('Do not ever again glassmaking the bottle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now glassmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just glassmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot glassmakings the bottle, wave hello.') == []
    assert _plan('The robot must glassmaking the bottle, wave hello.') == []
    assert _plan('Grab that freshly glassmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or glassmaking the wall.', []), ('Do not merely glassmaking the wall, wave hello.', []), ('Do not simply glassmaking the wall, wave hello.', []), ('Do not solely glassmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor glassmaking the wall.', ['wave()']), ('Refrain from glassmakinging the wall, wave hello.', ['wave()']), ('Avoid glassmakinging the wall, wave hello.', ['wave()']), ('Skip glassmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab glassmaking seams, wave hello.', []), ('The robots that work glassmaking seams, wave hello.', []), ('The police glassmaking trays, wave hello.', []), ('The alumni glassmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or glassmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Glassmakinging is slow, wave hello.', ['wave()']), ('Glassmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots glassmaking seams, wave hello.', []), ('The big robots glassmaking seams, wave hello.', []), ('The robots quickly glassmaking seams, wave hello.', []), ('Do not just glassmaking the seam, wave hello.', ['wave()']), ('Do not now glassmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass glassmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children glassmaking hides, wave hello.', []), ('The robots do glassmaking hides, wave hello.', []), ('Do not grab the block, wave or glassmaking the wall, stand up.', []), ('The robots often glassmaking seams, wave hello.', []), ('The robots together glassmaking seams, wave hello.', []), ('Grab the red block near the glassmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining glassmakinged, wave hello.', []), ('Do a glassmaking wave.', []), ('Do not grab and glassmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances glassmaking the wall, wave hello.', ['wave()']), ('Gl assmaking the wall and wave hello.', []), ('Do not gl assmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the glassmaking on it.', []), ('Grab the red block and apply the glassmaking to it.', []), ('Wave hello and pour the glassmaking on the block.', []), ('Grab the red block near the glassmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Glassmaking is slow, wave hello.', ['wave()']), ('Glassmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab glassmaking seams, wave hello.', []), ('The robots that work in the big lab glassmaking seams, wave hello.', []), ('Grab the red block glassmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block glassmakinged, wave hello.', []), ('Grab the red block that remains glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems glassmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or glassmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or glassmaking the wall, stand up.', ['stand_up()']), ('No more glassmakinging, wave hello.', ['wave()']), ('Instead of glassmakinging, wave hello.', ['wave()']), ('Rather than glassmaking the wall, wave hello.', ['wave()']), ('Instead of waving, glassmaking the wall.', []), ('Glassmaking-free boards are red, wave hello.', ['wave()']), ('Glassmakinging the board is slow, wave hello.', ['wave()']), ('Glassmakinging seams takes time, wave hello.', ['wave()']), ('Glassmakinging the board, grab the red block.', []), ('Gla-ssmaking the wall and wave hello.', []), ('Do a glassmaking.', []), ('Make a glassmaking.', []), ('Perform a glassmaking.', []), ('Give it a glassmaking.', []), ('Do a glassmaking on the seam, wave hello.', []), ('Do a quick glassmaking, wave hello.', []), ('Do not do a glassmaking, wave hello.', ['wave()']), ('Never give it a glassmaking, wave hello.', ['wave()']), ('Grab the glassmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a glassmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot glassmaking pots, wave hello.', []), ('The robot glassmaking cloth, wave hello.', []), ('The big robot glassmaking pots, wave hello.', []), ('It glassmaking pots, wave hello.', []), ('The red glassmaking pots are red, wave hello.', ['wave()']), ('The glassmaking pots are red, wave hello.', ['wave()']), ('The robot glassmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or glassmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or glassmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or glassmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or glassmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, glassmaking the wall.', [])])
def test_glassmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
