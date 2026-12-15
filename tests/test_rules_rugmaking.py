"""Rugmaking instruction must not plan the rest and report success.

No whitelist skill can rugmaking, so planning the rest of the instruction
would seal a successful episode for rugmakinging that never happened. The
planner must return no plan instead, while negated ("do not rugmaking",
"without rugmakinging", coordinated "do not grab or rugmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old rugmaking bin", "my red rugmaking bin", "the freshly rugmakinged red block") --
and passive descriptions ("the red block that was rugmakinged", "was just
rugmakinged", "that got rugmakinged", "that is getting rugmakinged") plan exactly as
before, and stop still wins. "Do not only rugmaking ..." stays an
instruction; "do not ever again rugmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot rugmakings
the rug", "The robot must rugmaking the rug"), while the demonstrative form
"Grab that freshly rugmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Rugmaking the rug and wave hello.', 'Rugmakinging the rug, grab the red block.', 'Grab the red block, then rugmaking the rug.', 'He rugmakings the rug, wave hello.', 'Never wave, rugmaking the rug and grab the red block.', 'Rugmaking the rug, then stand up.'])
def test_rugmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not rugmaking the rug, wave hello.', ['wave()']), ('Without rugmakinging the rug, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never rugmaking the rug, wave hello.', ['wave()']), ('Do not ever rugmaking the rug, wave hello.', ['wave()']), ('Cannot rugmaking the rug, wave hello.', ['wave()']), ("Shouldn't rugmaking the rug, wave hello.", ['wave()']), ('Do not quickly rugmaking the rug, wave hello.', ['wave()']), ('Grab the red block near the rugmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red rugmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly rugmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old rugmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red rugmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets rugmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or rugmaking the rug, stand up.', ['stand_up()']), ('Do not grab the big red block or rugmaking the rug, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_rugmaking():
    assert _plan('Stop rugmakinging the rug.') == ['stop()']


def test_rugmaking_review_controls():
    assert _plan('Do not only rugmaking the rug, wave hello.') == []
    assert _plan('Do not ever again rugmaking the rug, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now rugmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just rugmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot rugmakings the rug, wave hello.') == []
    assert _plan('The robot must rugmaking the rug, wave hello.') == []
    assert _plan('Grab that freshly rugmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or rugmaking the wall.', []), ('Do not merely rugmaking the wall, wave hello.', []), ('Do not simply rugmaking the wall, wave hello.', []), ('Do not solely rugmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor rugmaking the wall.', ['wave()']), ('Refrain from rugmakinging the wall, wave hello.', ['wave()']), ('Avoid rugmakinging the wall, wave hello.', ['wave()']), ('Skip rugmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab rugmaking seams, wave hello.', []), ('The robots that work rugmaking seams, wave hello.', []), ('The police rugmaking trays, wave hello.', []), ('The alumni rugmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or rugmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Rugmakinging is slow, wave hello.', ['wave()']), ('Rugmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots rugmaking seams, wave hello.', []), ('The big robots rugmaking seams, wave hello.', []), ('The robots quickly rugmaking seams, wave hello.', []), ('Do not just rugmaking the seam, wave hello.', ['wave()']), ('Do not now rugmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass rugmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children rugmaking hides, wave hello.', []), ('The robots do rugmaking hides, wave hello.', []), ('Do not grab the block, wave or rugmaking the wall, stand up.', []), ('The robots often rugmaking seams, wave hello.', []), ('The robots together rugmaking seams, wave hello.', []), ('Grab the red block near the rugmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining rugmakinged, wave hello.', []), ('Do a rugmaking wave.', []), ('Do not grab and rugmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances rugmaking the wall, wave hello.', ['wave()']), ('Ru gmaking the wall and wave hello.', []), ('Do not ru gmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the rugmaking on it.', []), ('Grab the red block and apply the rugmaking to it.', []), ('Wave hello and pour the rugmaking on the block.', []), ('Grab the red block near the rugmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Rugmaking is slow, wave hello.', ['wave()']), ('Rugmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab rugmaking seams, wave hello.', []), ('The robots that work in the big lab rugmaking seams, wave hello.', []), ('Grab the red block rugmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block rugmakinged, wave hello.', []), ('Grab the red block that remains rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems rugmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or rugmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or rugmaking the wall, stand up.', ['stand_up()']), ('No more rugmakinging, wave hello.', ['wave()']), ('Instead of rugmakinging, wave hello.', ['wave()']), ('Rather than rugmaking the wall, wave hello.', ['wave()']), ('Instead of waving, rugmaking the wall.', []), ('Rugmaking-free boards are red, wave hello.', ['wave()']), ('Rugmakinging the board is slow, wave hello.', ['wave()']), ('Rugmakinging seams takes time, wave hello.', ['wave()']), ('Rugmakinging the board, grab the red block.', []), ('Rug-making the wall and wave hello.', []), ('Do a rugmaking.', []), ('Make a rugmaking.', []), ('Perform a rugmaking.', []), ('Give it a rugmaking.', []), ('Do a rugmaking on the seam, wave hello.', []), ('Do a quick rugmaking, wave hello.', []), ('Do not do a rugmaking, wave hello.', ['wave()']), ('Never give it a rugmaking, wave hello.', ['wave()']), ('Grab the rugmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a rugmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot rugmaking pots, wave hello.', []), ('The robot rugmaking cloth, wave hello.', []), ('The big robot rugmaking pots, wave hello.', []), ('It rugmaking pots, wave hello.', []), ('The red rugmaking pots are red, wave hello.', ['wave()']), ('The rugmaking pots are red, wave hello.', ['wave()']), ('The robot rugmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or rugmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or rugmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or rugmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or rugmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, rugmaking the wall.', [])])
def test_rugmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
