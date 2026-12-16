"""Filmmaking instruction must not plan the rest and report success.

No whitelist skill can filmmaking, so planning the rest of the instruction
would seal a successful episode for filmmakinging that never happened. The
planner must return no plan instead, while negated ("do not filmmaking",
"without filmmakinging", coordinated "do not grab or filmmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old filmmaking bin", "my red filmmaking bin", "the freshly filmmakinged red block") --
and passive descriptions ("the red block that was filmmakinged", "was just
filmmakinged", "that got filmmakinged", "that is getting filmmakinged") plan exactly as
before, and stop still wins. "Do not only filmmaking ..." stays an
instruction; "do not ever again filmmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot filmmakings
the scene", "The robot must filmmaking the scene"), while the demonstrative form
"Grab that freshly filmmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Filmmaking the scene and wave hello.', 'Filmmakinging the scene, grab the red block.', 'Grab the red block, then filmmaking the scene.', 'He filmmakings the scene, wave hello.', 'Never wave, filmmaking the scene and grab the red block.', 'Filmmaking the scene, then stand up.'])
def test_filmmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not filmmaking the scene, wave hello.', ['wave()']), ('Without filmmakinging the scene, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never filmmaking the scene, wave hello.', ['wave()']), ('Do not ever filmmaking the scene, wave hello.', ['wave()']), ('Cannot filmmaking the scene, wave hello.', ['wave()']), ("Shouldn't filmmaking the scene, wave hello.", ['wave()']), ('Do not quickly filmmaking the scene, wave hello.', ['wave()']), ('Grab the red block near the filmmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red filmmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly filmmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old filmmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red filmmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets filmmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or filmmaking the scene, stand up.', ['stand_up()']), ('Do not grab the big red block or filmmaking the scene, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_filmmaking():
    assert _plan('Stop filmmakinging the scene.') == ['stop()']


def test_filmmaking_review_controls():
    assert _plan('Do not only filmmaking the scene, wave hello.') == []
    assert _plan('Do not ever again filmmaking the scene, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now filmmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just filmmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot filmmakings the scene, wave hello.') == []
    assert _plan('The robot must filmmaking the scene, wave hello.') == []
    assert _plan('Grab that freshly filmmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or filmmaking the wall.', []), ('Do not merely filmmaking the wall, wave hello.', []), ('Do not simply filmmaking the wall, wave hello.', []), ('Do not solely filmmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor filmmaking the wall.', ['wave()']), ('Refrain from filmmakinging the wall, wave hello.', ['wave()']), ('Avoid filmmakinging the wall, wave hello.', ['wave()']), ('Skip filmmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab filmmaking seams, wave hello.', []), ('The robots that work filmmaking seams, wave hello.', []), ('The police filmmaking trays, wave hello.', []), ('The alumni filmmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or filmmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Filmmakinging is slow, wave hello.', ['wave()']), ('Filmmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots filmmaking seams, wave hello.', []), ('The big robots filmmaking seams, wave hello.', []), ('The robots quickly filmmaking seams, wave hello.', []), ('Do not just filmmaking the seam, wave hello.', ['wave()']), ('Do not now filmmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass filmmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children filmmaking hides, wave hello.', []), ('The robots do filmmaking hides, wave hello.', []), ('Do not grab the block, wave or filmmaking the wall, stand up.', []), ('The robots often filmmaking seams, wave hello.', []), ('The robots together filmmaking seams, wave hello.', []), ('Grab the red block near the filmmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining filmmakinged, wave hello.', []), ('Do a filmmaking wave.', []), ('Do not grab and filmmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances filmmaking the wall, wave hello.', ['wave()']), ('Fi lmmaking the wall and wave hello.', []), ('Do not fi lmmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the filmmaking on it.', []), ('Grab the red block and apply the filmmaking to it.', []), ('Wave hello and pour the filmmaking on the block.', []), ('Grab the red block near the filmmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Filmmaking is slow, wave hello.', ['wave()']), ('Filmmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab filmmaking seams, wave hello.', []), ('The robots that work in the big lab filmmaking seams, wave hello.', []), ('Grab the red block filmmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block filmmakinged, wave hello.', []), ('Grab the red block that remains filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems filmmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or filmmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or filmmaking the wall, stand up.', ['stand_up()']), ('No more filmmakinging, wave hello.', ['wave()']), ('Instead of filmmakinging, wave hello.', ['wave()']), ('Rather than filmmaking the wall, wave hello.', ['wave()']), ('Instead of waving, filmmaking the wall.', []), ('Filmmaking-free boards are red, wave hello.', ['wave()']), ('Filmmakinging the board is slow, wave hello.', ['wave()']), ('Filmmakinging seams takes time, wave hello.', ['wave()']), ('Filmmakinging the board, grab the red block.', []), ('Fil-mmaking the wall and wave hello.', []), ('Do a filmmaking.', []), ('Make a filmmaking.', []), ('Perform a filmmaking.', []), ('Give it a filmmaking.', []), ('Do a filmmaking on the seam, wave hello.', []), ('Do a quick filmmaking, wave hello.', []), ('Do not do a filmmaking, wave hello.', ['wave()']), ('Never give it a filmmaking, wave hello.', ['wave()']), ('Grab the filmmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a filmmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot filmmaking pots, wave hello.', []), ('The robot filmmaking cloth, wave hello.', []), ('The big robot filmmaking pots, wave hello.', []), ('It filmmaking pots, wave hello.', []), ('The red filmmaking pots are red, wave hello.', ['wave()']), ('The filmmaking pots are red, wave hello.', ['wave()']), ('The robot filmmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or filmmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or filmmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or filmmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or filmmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, filmmaking the wall.', [])])
def test_filmmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
