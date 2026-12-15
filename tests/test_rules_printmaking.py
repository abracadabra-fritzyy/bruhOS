"""Printmaking instruction must not plan the rest and report success.

No whitelist skill can printmaking, so planning the rest of the instruction
would seal a successful episode for printmakinging that never happened. The
planner must return no plan instead, while negated ("do not printmaking",
"without printmakinging", coordinated "do not grab or printmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old printmaking bin", "my red printmaking bin", "the freshly printmakinged red block") --
and passive descriptions ("the red block that was printmakinged", "was just
printmakinged", "that got printmakinged", "that is getting printmakinged") plan exactly as
before, and stop still wins. "Do not only printmaking ..." stays an
instruction; "do not ever again printmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot printmakings
the print", "The robot must printmaking the print"), while the demonstrative form
"Grab that freshly printmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Printmaking the print and wave hello.', 'Printmakinging the print, grab the red block.', 'Grab the red block, then printmaking the print.', 'He printmakings the print, wave hello.', 'Never wave, printmaking the print and grab the red block.', 'Printmaking the print, then stand up.'])
def test_printmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not printmaking the print, wave hello.', ['wave()']), ('Without printmakinging the print, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never printmaking the print, wave hello.', ['wave()']), ('Do not ever printmaking the print, wave hello.', ['wave()']), ('Cannot printmaking the print, wave hello.', ['wave()']), ("Shouldn't printmaking the print, wave hello.", ['wave()']), ('Do not quickly printmaking the print, wave hello.', ['wave()']), ('Grab the red block near the printmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red printmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly printmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old printmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red printmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets printmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or printmaking the print, stand up.', ['stand_up()']), ('Do not grab the big red block or printmaking the print, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_printmaking():
    assert _plan('Stop printmakinging the print.') == ['stop()']


def test_printmaking_review_controls():
    assert _plan('Do not only printmaking the print, wave hello.') == []
    assert _plan('Do not ever again printmaking the print, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now printmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just printmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot printmakings the print, wave hello.') == []
    assert _plan('The robot must printmaking the print, wave hello.') == []
    assert _plan('Grab that freshly printmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or printmaking the wall.', []), ('Do not merely printmaking the wall, wave hello.', []), ('Do not simply printmaking the wall, wave hello.', []), ('Do not solely printmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor printmaking the wall.', ['wave()']), ('Refrain from printmakinging the wall, wave hello.', ['wave()']), ('Avoid printmakinging the wall, wave hello.', ['wave()']), ('Skip printmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab printmaking seams, wave hello.', []), ('The robots that work printmaking seams, wave hello.', []), ('The police printmaking trays, wave hello.', []), ('The alumni printmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or printmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Printmakinging is slow, wave hello.', ['wave()']), ('Printmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots printmaking seams, wave hello.', []), ('The big robots printmaking seams, wave hello.', []), ('The robots quickly printmaking seams, wave hello.', []), ('Do not just printmaking the seam, wave hello.', ['wave()']), ('Do not now printmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass printmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children printmaking hides, wave hello.', []), ('The robots do printmaking hides, wave hello.', []), ('Do not grab the block, wave or printmaking the wall, stand up.', []), ('The robots often printmaking seams, wave hello.', []), ('The robots together printmaking seams, wave hello.', []), ('Grab the red block near the printmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining printmakinged, wave hello.', []), ('Do a printmaking wave.', []), ('Do not grab and printmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances printmaking the wall, wave hello.', ['wave()']), ('Pr intmaking the wall and wave hello.', []), ('Do not pr intmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the printmaking on it.', []), ('Grab the red block and apply the printmaking to it.', []), ('Wave hello and pour the printmaking on the block.', []), ('Grab the red block near the printmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Printmaking is slow, wave hello.', ['wave()']), ('Printmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab printmaking seams, wave hello.', []), ('The robots that work in the big lab printmaking seams, wave hello.', []), ('Grab the red block printmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block printmakinged, wave hello.', []), ('Grab the red block that remains printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems printmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or printmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or printmaking the wall, stand up.', ['stand_up()']), ('No more printmakinging, wave hello.', ['wave()']), ('Instead of printmakinging, wave hello.', ['wave()']), ('Rather than printmaking the wall, wave hello.', ['wave()']), ('Instead of waving, printmaking the wall.', []), ('Printmaking-free boards are red, wave hello.', ['wave()']), ('Printmakinging the board is slow, wave hello.', ['wave()']), ('Printmakinging seams takes time, wave hello.', ['wave()']), ('Printmakinging the board, grab the red block.', []), ('Pri-ntmaking the wall and wave hello.', []), ('Do a printmaking.', []), ('Make a printmaking.', []), ('Perform a printmaking.', []), ('Give it a printmaking.', []), ('Do a printmaking on the seam, wave hello.', []), ('Do a quick printmaking, wave hello.', []), ('Do not do a printmaking, wave hello.', ['wave()']), ('Never give it a printmaking, wave hello.', ['wave()']), ('Grab the printmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a printmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot printmaking pots, wave hello.', []), ('The robot printmaking cloth, wave hello.', []), ('The big robot printmaking pots, wave hello.', []), ('It printmaking pots, wave hello.', []), ('The red printmaking pots are red, wave hello.', ['wave()']), ('The printmaking pots are red, wave hello.', ['wave()']), ('The robot printmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or printmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or printmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or printmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or printmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, printmaking the wall.', [])])
def test_printmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
