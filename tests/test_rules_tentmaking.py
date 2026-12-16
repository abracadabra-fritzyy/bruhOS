"""Tentmaking instruction must not plan the rest and report success.

No whitelist skill can tentmaking, so planning the rest of the instruction
would seal a successful episode for tentmakinging that never happened. The
planner must return no plan instead, while negated ("do not tentmaking",
"without tentmakinging", coordinated "do not grab or tentmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tentmaking bin", "my red tentmaking bin", "the freshly tentmakinged red block") --
and passive descriptions ("the red block that was tentmakinged", "was just
tentmakinged", "that got tentmakinged", "that is getting tentmakinged") plan exactly as
before, and stop still wins. "Do not only tentmaking ..." stays an
instruction; "do not ever again tentmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tentmakings
the canopy", "The robot must tentmaking the canopy"), while the demonstrative form
"Grab that freshly tentmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tentmaking the canopy and wave hello.', 'Tentmakinging the canopy, grab the red block.', 'Grab the red block, then tentmaking the canopy.', 'He tentmakings the canopy, wave hello.', 'Never wave, tentmaking the canopy and grab the red block.', 'Tentmaking the canopy, then stand up.'])
def test_tentmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tentmaking the canopy, wave hello.', ['wave()']), ('Without tentmakinging the canopy, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tentmaking the canopy, wave hello.', ['wave()']), ('Do not ever tentmaking the canopy, wave hello.', ['wave()']), ('Cannot tentmaking the canopy, wave hello.', ['wave()']), ("Shouldn't tentmaking the canopy, wave hello.", ['wave()']), ('Do not quickly tentmaking the canopy, wave hello.', ['wave()']), ('Grab the red block near the tentmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tentmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tentmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tentmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tentmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tentmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tentmaking the canopy, stand up.', ['stand_up()']), ('Do not grab the big red block or tentmaking the canopy, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tentmaking():
    assert _plan('Stop tentmakinging the canopy.') == ['stop()']


def test_tentmaking_review_controls():
    assert _plan('Do not only tentmaking the canopy, wave hello.') == []
    assert _plan('Do not ever again tentmaking the canopy, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tentmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tentmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tentmakings the canopy, wave hello.') == []
    assert _plan('The robot must tentmaking the canopy, wave hello.') == []
    assert _plan('Grab that freshly tentmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tentmaking the wall.', []), ('Do not merely tentmaking the wall, wave hello.', []), ('Do not simply tentmaking the wall, wave hello.', []), ('Do not solely tentmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor tentmaking the wall.', ['wave()']), ('Refrain from tentmakinging the wall, wave hello.', ['wave()']), ('Avoid tentmakinging the wall, wave hello.', ['wave()']), ('Skip tentmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab tentmaking seams, wave hello.', []), ('The robots that work tentmaking seams, wave hello.', []), ('The police tentmaking trays, wave hello.', []), ('The alumni tentmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or tentmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Tentmakinging is slow, wave hello.', ['wave()']), ('Tentmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tentmaking seams, wave hello.', []), ('The big robots tentmaking seams, wave hello.', []), ('The robots quickly tentmaking seams, wave hello.', []), ('Do not just tentmaking the seam, wave hello.', ['wave()']), ('Do not now tentmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tentmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tentmaking hides, wave hello.', []), ('The robots do tentmaking hides, wave hello.', []), ('Do not grab the block, wave or tentmaking the wall, stand up.', []), ('The robots often tentmaking seams, wave hello.', []), ('The robots together tentmaking seams, wave hello.', []), ('Grab the red block near the tentmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tentmakinged, wave hello.', []), ('Do a tentmaking wave.', []), ('Do not grab and tentmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances tentmaking the wall, wave hello.', ['wave()']), ('Te ntmaking the wall and wave hello.', []), ('Do not te ntmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the tentmaking on it.', []), ('Grab the red block and apply the tentmaking to it.', []), ('Wave hello and pour the tentmaking on the block.', []), ('Grab the red block near the tentmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tentmaking is slow, wave hello.', ['wave()']), ('Tentmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tentmaking seams, wave hello.', []), ('The robots that work in the big lab tentmaking seams, wave hello.', []), ('Grab the red block tentmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tentmakinged, wave hello.', []), ('Grab the red block that remains tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tentmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tentmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tentmaking the wall, stand up.', ['stand_up()']), ('No more tentmakinging, wave hello.', ['wave()']), ('Instead of tentmakinging, wave hello.', ['wave()']), ('Rather than tentmaking the wall, wave hello.', ['wave()']), ('Instead of waving, tentmaking the wall.', []), ('Tentmaking-free boards are red, wave hello.', ['wave()']), ('Tentmakinging the board is slow, wave hello.', ['wave()']), ('Tentmakinging seams takes time, wave hello.', ['wave()']), ('Tentmakinging the board, grab the red block.', []), ('Ten-tmaking the wall and wave hello.', []), ('Do a tentmaking.', []), ('Make a tentmaking.', []), ('Perform a tentmaking.', []), ('Give it a tentmaking.', []), ('Do a tentmaking on the seam, wave hello.', []), ('Do a quick tentmaking, wave hello.', []), ('Do not do a tentmaking, wave hello.', ['wave()']), ('Never give it a tentmaking, wave hello.', ['wave()']), ('Grab the tentmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tentmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tentmaking pots, wave hello.', []), ('The robot tentmaking cloth, wave hello.', []), ('The big robot tentmaking pots, wave hello.', []), ('It tentmaking pots, wave hello.', []), ('The red tentmaking pots are red, wave hello.', ['wave()']), ('The tentmaking pots are red, wave hello.', ['wave()']), ('The robot tentmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tentmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tentmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tentmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tentmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tentmaking the wall.', [])])
def test_tentmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
