"""Soapmaking instruction must not plan the rest and report success.

No whitelist skill can soapmaking, so planning the rest of the instruction
would seal a successful episode for soapmakinging that never happened. The
planner must return no plan instead, while negated ("do not soapmaking",
"without soapmakinging", coordinated "do not grab or soapmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old soapmaking bin", "my red soapmaking bin", "the freshly soapmakinged red block") --
and passive descriptions ("the red block that was soapmakinged", "was just
soapmakinged", "that got soapmakinged", "that is getting soapmakinged") plan exactly as
before, and stop still wins. "Do not only soapmaking ..." stays an
instruction; "do not ever again soapmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot soapmakings
the soap", "The robot must soapmaking the soap"), while the demonstrative form
"Grab that freshly soapmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Soapmaking the soap and wave hello.', 'Soapmakinging the soap, grab the red block.', 'Grab the red block, then soapmaking the soap.', 'He soapmakings the soap, wave hello.', 'Never wave, soapmaking the soap and grab the red block.', 'Soapmaking the soap, then stand up.'])
def test_soapmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not soapmaking the soap, wave hello.', ['wave()']), ('Without soapmakinging the soap, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never soapmaking the soap, wave hello.', ['wave()']), ('Do not ever soapmaking the soap, wave hello.', ['wave()']), ('Cannot soapmaking the soap, wave hello.', ['wave()']), ("Shouldn't soapmaking the soap, wave hello.", ['wave()']), ('Do not quickly soapmaking the soap, wave hello.', ['wave()']), ('Grab the red block near the soapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red soapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly soapmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old soapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red soapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets soapmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or soapmaking the soap, stand up.', ['stand_up()']), ('Do not grab the big red block or soapmaking the soap, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_soapmaking():
    assert _plan('Stop soapmakinging the soap.') == ['stop()']


def test_soapmaking_review_controls():
    assert _plan('Do not only soapmaking the soap, wave hello.') == []
    assert _plan('Do not ever again soapmaking the soap, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now soapmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just soapmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot soapmakings the soap, wave hello.') == []
    assert _plan('The robot must soapmaking the soap, wave hello.') == []
    assert _plan('Grab that freshly soapmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or soapmaking the wall.', []), ('Do not merely soapmaking the wall, wave hello.', []), ('Do not simply soapmaking the wall, wave hello.', []), ('Do not solely soapmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor soapmaking the wall.', ['wave()']), ('Refrain from soapmakinging the wall, wave hello.', ['wave()']), ('Avoid soapmakinging the wall, wave hello.', ['wave()']), ('Skip soapmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab soapmaking seams, wave hello.', []), ('The robots that work soapmaking seams, wave hello.', []), ('The police soapmaking trays, wave hello.', []), ('The alumni soapmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or soapmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Soapmakinging is slow, wave hello.', ['wave()']), ('Soapmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots soapmaking seams, wave hello.', []), ('The big robots soapmaking seams, wave hello.', []), ('The robots quickly soapmaking seams, wave hello.', []), ('Do not just soapmaking the seam, wave hello.', ['wave()']), ('Do not now soapmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass soapmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children soapmaking hides, wave hello.', []), ('The robots do soapmaking hides, wave hello.', []), ('Do not grab the block, wave or soapmaking the wall, stand up.', []), ('The robots often soapmaking seams, wave hello.', []), ('The robots together soapmaking seams, wave hello.', []), ('Grab the red block near the soapmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining soapmakinged, wave hello.', []), ('Do a soapmaking wave.', []), ('Do not grab and soapmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances soapmaking the wall, wave hello.', ['wave()']), ('So apmaking the wall and wave hello.', []), ('Do not so apmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the soapmaking on it.', []), ('Grab the red block and apply the soapmaking to it.', []), ('Wave hello and pour the soapmaking on the block.', []), ('Grab the red block near the soapmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Soapmaking is slow, wave hello.', ['wave()']), ('Soapmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab soapmaking seams, wave hello.', []), ('The robots that work in the big lab soapmaking seams, wave hello.', []), ('Grab the red block soapmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block soapmakinged, wave hello.', []), ('Grab the red block that remains soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems soapmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or soapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or soapmaking the wall, stand up.', ['stand_up()']), ('No more soapmakinging, wave hello.', ['wave()']), ('Instead of soapmakinging, wave hello.', ['wave()']), ('Rather than soapmaking the wall, wave hello.', ['wave()']), ('Instead of waving, soapmaking the wall.', []), ('Soapmaking-free boards are red, wave hello.', ['wave()']), ('Soapmakinging the board is slow, wave hello.', ['wave()']), ('Soapmakinging seams takes time, wave hello.', ['wave()']), ('Soapmakinging the board, grab the red block.', []), ('Soa-pmaking the wall and wave hello.', []), ('Do a soapmaking.', []), ('Make a soapmaking.', []), ('Perform a soapmaking.', []), ('Give it a soapmaking.', []), ('Do a soapmaking on the seam, wave hello.', []), ('Do a quick soapmaking, wave hello.', []), ('Do not do a soapmaking, wave hello.', ['wave()']), ('Never give it a soapmaking, wave hello.', ['wave()']), ('Grab the soapmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a soapmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot soapmaking pots, wave hello.', []), ('The robot soapmaking cloth, wave hello.', []), ('The big robot soapmaking pots, wave hello.', []), ('It soapmaking pots, wave hello.', []), ('The red soapmaking pots are red, wave hello.', ['wave()']), ('The soapmaking pots are red, wave hello.', ['wave()']), ('The robot soapmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or soapmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or soapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or soapmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or soapmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, soapmaking the wall.', [])])
def test_soapmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
