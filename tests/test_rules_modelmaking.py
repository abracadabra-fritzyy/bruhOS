"""Modelmaking instruction must not plan the rest and report success.

No whitelist skill can modelmaking, so planning the rest of the instruction
would seal a successful episode for modelmakinging that never happened. The
planner must return no plan instead, while negated ("do not modelmaking",
"without modelmakinging", coordinated "do not grab or modelmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old modelmaking bin", "my red modelmaking bin", "the freshly modelmakinged red block") --
and passive descriptions ("the red block that was modelmakinged", "was just
modelmakinged", "that got modelmakinged", "that is getting modelmakinged") plan exactly as
before, and stop still wins. "Do not only modelmaking ..." stays an
instruction; "do not ever again modelmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot modelmakings
the ship", "The robot must modelmaking the ship"), while the demonstrative form
"Grab that freshly modelmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Modelmaking the ship and wave hello.', 'Modelmakinging the ship, grab the red block.', 'Grab the red block, then modelmaking the ship.', 'He modelmakings the ship, wave hello.', 'Never wave, modelmaking the ship and grab the red block.', 'Modelmaking the ship, then stand up.'])
def test_modelmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not modelmaking the ship, wave hello.', ['wave()']), ('Without modelmakinging the ship, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never modelmaking the ship, wave hello.', ['wave()']), ('Do not ever modelmaking the ship, wave hello.', ['wave()']), ('Cannot modelmaking the ship, wave hello.', ['wave()']), ("Shouldn't modelmaking the ship, wave hello.", ['wave()']), ('Do not quickly modelmaking the ship, wave hello.', ['wave()']), ('Grab the red block near the modelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red modelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly modelmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old modelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red modelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets modelmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or modelmaking the ship, stand up.', ['stand_up()']), ('Do not grab the big red block or modelmaking the ship, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_modelmaking():
    assert _plan('Stop modelmakinging the ship.') == ['stop()']


def test_modelmaking_review_controls():
    assert _plan('Do not only modelmaking the ship, wave hello.') == []
    assert _plan('Do not ever again modelmaking the ship, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now modelmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just modelmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot modelmakings the ship, wave hello.') == []
    assert _plan('The robot must modelmaking the ship, wave hello.') == []
    assert _plan('Grab that freshly modelmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or modelmaking the wall.', []), ('Do not merely modelmaking the wall, wave hello.', []), ('Do not simply modelmaking the wall, wave hello.', []), ('Do not solely modelmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor modelmaking the wall.', ['wave()']), ('Refrain from modelmakinging the wall, wave hello.', ['wave()']), ('Avoid modelmakinging the wall, wave hello.', ['wave()']), ('Skip modelmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab modelmaking seams, wave hello.', []), ('The robots that work modelmaking seams, wave hello.', []), ('The police modelmaking trays, wave hello.', []), ('The alumni modelmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or modelmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Modelmakinging is slow, wave hello.', ['wave()']), ('Modelmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots modelmaking seams, wave hello.', []), ('The big robots modelmaking seams, wave hello.', []), ('The robots quickly modelmaking seams, wave hello.', []), ('Do not just modelmaking the seam, wave hello.', ['wave()']), ('Do not now modelmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass modelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children modelmaking hides, wave hello.', []), ('The robots do modelmaking hides, wave hello.', []), ('Do not grab the block, wave or modelmaking the wall, stand up.', []), ('The robots often modelmaking seams, wave hello.', []), ('The robots together modelmaking seams, wave hello.', []), ('Grab the red block near the modelmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining modelmakinged, wave hello.', []), ('Do a modelmaking wave.', []), ('Do not grab and modelmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances modelmaking the wall, wave hello.', ['wave()']), ('Mo delmaking the wall and wave hello.', []), ('Do not mo delmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the modelmaking on it.', []), ('Grab the red block and apply the modelmaking to it.', []), ('Wave hello and pour the modelmaking on the block.', []), ('Grab the red block near the modelmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Modelmaking is slow, wave hello.', ['wave()']), ('Modelmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab modelmaking seams, wave hello.', []), ('The robots that work in the big lab modelmaking seams, wave hello.', []), ('Grab the red block modelmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block modelmakinged, wave hello.', []), ('Grab the red block that remains modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems modelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or modelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or modelmaking the wall, stand up.', ['stand_up()']), ('No more modelmakinging, wave hello.', ['wave()']), ('Instead of modelmakinging, wave hello.', ['wave()']), ('Rather than modelmaking the wall, wave hello.', ['wave()']), ('Instead of waving, modelmaking the wall.', []), ('Modelmaking-free boards are red, wave hello.', ['wave()']), ('Modelmakinging the board is slow, wave hello.', ['wave()']), ('Modelmakinging seams takes time, wave hello.', ['wave()']), ('Modelmakinging the board, grab the red block.', []), ('Mod-elmaking the wall and wave hello.', []), ('Do a modelmaking.', []), ('Make a modelmaking.', []), ('Perform a modelmaking.', []), ('Give it a modelmaking.', []), ('Do a modelmaking on the seam, wave hello.', []), ('Do a quick modelmaking, wave hello.', []), ('Do not do a modelmaking, wave hello.', ['wave()']), ('Never give it a modelmaking, wave hello.', ['wave()']), ('Grab the modelmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a modelmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot modelmaking pots, wave hello.', []), ('The robot modelmaking cloth, wave hello.', []), ('The big robot modelmaking pots, wave hello.', []), ('It modelmaking pots, wave hello.', []), ('The red modelmaking pots are red, wave hello.', ['wave()']), ('The modelmaking pots are red, wave hello.', ['wave()']), ('The robot modelmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or modelmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or modelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or modelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or modelmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, modelmaking the wall.', [])])
def test_modelmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
