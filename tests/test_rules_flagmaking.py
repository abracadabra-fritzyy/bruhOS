"""Flagmaking instruction must not plan the rest and report success.

No whitelist skill can flagmaking, so planning the rest of the instruction
would seal a successful episode for flagmakinging that never happened. The
planner must return no plan instead, while negated ("do not flagmaking",
"without flagmakinging", coordinated "do not grab or flagmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old flagmaking bin", "my red flagmaking bin", "the freshly flagmakinged red block") --
and passive descriptions ("the red block that was flagmakinged", "was just
flagmakinged", "that got flagmakinged", "that is getting flagmakinged") plan exactly as
before, and stop still wins. "Do not only flagmaking ..." stays an
instruction; "do not ever again flagmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot flagmakings
the banner", "The robot must flagmaking the banner"), while the demonstrative form
"Grab that freshly flagmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Flagmaking the banner and wave hello.', 'Flagmakinging the banner, grab the red block.', 'Grab the red block, then flagmaking the banner.', 'He flagmakings the banner, wave hello.', 'Never wave, flagmaking the banner and grab the red block.', 'Flagmaking the banner, then stand up.'])
def test_flagmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not flagmaking the banner, wave hello.', ['wave()']), ('Without flagmakinging the banner, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never flagmaking the banner, wave hello.', ['wave()']), ('Do not ever flagmaking the banner, wave hello.', ['wave()']), ('Cannot flagmaking the banner, wave hello.', ['wave()']), ("Shouldn't flagmaking the banner, wave hello.", ['wave()']), ('Do not quickly flagmaking the banner, wave hello.', ['wave()']), ('Grab the red block near the flagmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red flagmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly flagmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old flagmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red flagmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets flagmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or flagmaking the banner, stand up.', ['stand_up()']), ('Do not grab the big red block or flagmaking the banner, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_flagmaking():
    assert _plan('Stop flagmakinging the banner.') == ['stop()']


def test_flagmaking_review_controls():
    assert _plan('Do not only flagmaking the banner, wave hello.') == []
    assert _plan('Do not ever again flagmaking the banner, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now flagmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just flagmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot flagmakings the banner, wave hello.') == []
    assert _plan('The robot must flagmaking the banner, wave hello.') == []
    assert _plan('Grab that freshly flagmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or flagmaking the wall.', []), ('Do not merely flagmaking the wall, wave hello.', []), ('Do not simply flagmaking the wall, wave hello.', []), ('Do not solely flagmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor flagmaking the wall.', ['wave()']), ('Refrain from flagmakinging the wall, wave hello.', ['wave()']), ('Avoid flagmakinging the wall, wave hello.', ['wave()']), ('Skip flagmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab flagmaking seams, wave hello.', []), ('The robots that work flagmaking seams, wave hello.', []), ('The police flagmaking trays, wave hello.', []), ('The alumni flagmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or flagmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Flagmakinging is slow, wave hello.', ['wave()']), ('Flagmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots flagmaking seams, wave hello.', []), ('The big robots flagmaking seams, wave hello.', []), ('The robots quickly flagmaking seams, wave hello.', []), ('Do not just flagmaking the seam, wave hello.', ['wave()']), ('Do not now flagmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass flagmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children flagmaking hides, wave hello.', []), ('The robots do flagmaking hides, wave hello.', []), ('Do not grab the block, wave or flagmaking the wall, stand up.', []), ('The robots often flagmaking seams, wave hello.', []), ('The robots together flagmaking seams, wave hello.', []), ('Grab the red block near the flagmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining flagmakinged, wave hello.', []), ('Do a flagmaking wave.', []), ('Do not grab and flagmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances flagmaking the wall, wave hello.', ['wave()']), ('Fl agmaking the wall and wave hello.', []), ('Do not fl agmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the flagmaking on it.', []), ('Grab the red block and apply the flagmaking to it.', []), ('Wave hello and pour the flagmaking on the block.', []), ('Grab the red block near the flagmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Flagmaking is slow, wave hello.', ['wave()']), ('Flagmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab flagmaking seams, wave hello.', []), ('The robots that work in the big lab flagmaking seams, wave hello.', []), ('Grab the red block flagmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block flagmakinged, wave hello.', []), ('Grab the red block that remains flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems flagmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or flagmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or flagmaking the wall, stand up.', ['stand_up()']), ('No more flagmakinging, wave hello.', ['wave()']), ('Instead of flagmakinging, wave hello.', ['wave()']), ('Rather than flagmaking the wall, wave hello.', ['wave()']), ('Instead of waving, flagmaking the wall.', []), ('Flagmaking-free boards are red, wave hello.', ['wave()']), ('Flagmakinging the board is slow, wave hello.', ['wave()']), ('Flagmakinging seams takes time, wave hello.', ['wave()']), ('Flagmakinging the board, grab the red block.', []), ('Fla-gmaking the wall and wave hello.', []), ('Do a flagmaking.', []), ('Make a flagmaking.', []), ('Perform a flagmaking.', []), ('Give it a flagmaking.', []), ('Do a flagmaking on the seam, wave hello.', []), ('Do a quick flagmaking, wave hello.', []), ('Do not do a flagmaking, wave hello.', ['wave()']), ('Never give it a flagmaking, wave hello.', ['wave()']), ('Grab the flagmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a flagmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot flagmaking pots, wave hello.', []), ('The robot flagmaking cloth, wave hello.', []), ('The big robot flagmaking pots, wave hello.', []), ('It flagmaking pots, wave hello.', []), ('The red flagmaking pots are red, wave hello.', ['wave()']), ('The flagmaking pots are red, wave hello.', ['wave()']), ('The robot flagmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or flagmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or flagmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or flagmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or flagmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, flagmaking the wall.', [])])
def test_flagmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
