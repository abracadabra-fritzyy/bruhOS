"""Signmaking instruction must not plan the rest and report success.

No whitelist skill can signmaking, so planning the rest of the instruction
would seal a successful episode for signmakinging that never happened. The
planner must return no plan instead, while negated ("do not signmaking",
"without signmakinging", coordinated "do not grab or signmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old signmaking bin", "my red signmaking bin", "the freshly signmakinged red block") --
and passive descriptions ("the red block that was signmakinged", "was just
signmakinged", "that got signmakinged", "that is getting signmakinged") plan exactly as
before, and stop still wins. "Do not only signmaking ..." stays an
instruction; "do not ever again signmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot signmakings
the plaque", "The robot must signmaking the plaque"), while the demonstrative form
"Grab that freshly signmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Signmaking the plaque and wave hello.', 'Signmakinging the plaque, grab the red block.', 'Grab the red block, then signmaking the plaque.', 'He signmakings the plaque, wave hello.', 'Never wave, signmaking the plaque and grab the red block.', 'Signmaking the plaque, then stand up.'])
def test_signmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not signmaking the plaque, wave hello.', ['wave()']), ('Without signmakinging the plaque, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never signmaking the plaque, wave hello.', ['wave()']), ('Do not ever signmaking the plaque, wave hello.', ['wave()']), ('Cannot signmaking the plaque, wave hello.', ['wave()']), ("Shouldn't signmaking the plaque, wave hello.", ['wave()']), ('Do not quickly signmaking the plaque, wave hello.', ['wave()']), ('Grab the red block near the signmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red signmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly signmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old signmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red signmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets signmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or signmaking the plaque, stand up.', ['stand_up()']), ('Do not grab the big red block or signmaking the plaque, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_signmaking():
    assert _plan('Stop signmakinging the plaque.') == ['stop()']


def test_signmaking_review_controls():
    assert _plan('Do not only signmaking the plaque, wave hello.') == []
    assert _plan('Do not ever again signmaking the plaque, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now signmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just signmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot signmakings the plaque, wave hello.') == []
    assert _plan('The robot must signmaking the plaque, wave hello.') == []
    assert _plan('Grab that freshly signmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or signmaking the wall.', []), ('Do not merely signmaking the wall, wave hello.', []), ('Do not simply signmaking the wall, wave hello.', []), ('Do not solely signmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor signmaking the wall.', ['wave()']), ('Refrain from signmakinging the wall, wave hello.', ['wave()']), ('Avoid signmakinging the wall, wave hello.', ['wave()']), ('Skip signmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab signmaking seams, wave hello.', []), ('The robots that work signmaking seams, wave hello.', []), ('The police signmaking trays, wave hello.', []), ('The alumni signmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or signmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Signmakinging is slow, wave hello.', ['wave()']), ('Signmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots signmaking seams, wave hello.', []), ('The big robots signmaking seams, wave hello.', []), ('The robots quickly signmaking seams, wave hello.', []), ('Do not just signmaking the seam, wave hello.', ['wave()']), ('Do not now signmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass signmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children signmaking hides, wave hello.', []), ('The robots do signmaking hides, wave hello.', []), ('Do not grab the block, wave or signmaking the wall, stand up.', []), ('The robots often signmaking seams, wave hello.', []), ('The robots together signmaking seams, wave hello.', []), ('Grab the red block near the signmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining signmakinged, wave hello.', []), ('Do a signmaking wave.', []), ('Do not grab and signmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances signmaking the wall, wave hello.', ['wave()']), ('Si gnmaking the wall and wave hello.', []), ('Do not si gnmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the signmaking on it.', []), ('Grab the red block and apply the signmaking to it.', []), ('Wave hello and pour the signmaking on the block.', []), ('Grab the red block near the signmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Signmaking is slow, wave hello.', ['wave()']), ('Signmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab signmaking seams, wave hello.', []), ('The robots that work in the big lab signmaking seams, wave hello.', []), ('Grab the red block signmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block signmakinged, wave hello.', []), ('Grab the red block that remains signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems signmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or signmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or signmaking the wall, stand up.', ['stand_up()']), ('No more signmakinging, wave hello.', ['wave()']), ('Instead of signmakinging, wave hello.', ['wave()']), ('Rather than signmaking the wall, wave hello.', ['wave()']), ('Instead of waving, signmaking the wall.', []), ('Signmaking-free boards are red, wave hello.', ['wave()']), ('Signmakinging the board is slow, wave hello.', ['wave()']), ('Signmakinging seams takes time, wave hello.', ['wave()']), ('Signmakinging the board, grab the red block.', []), ('Sig-nmaking the wall and wave hello.', []), ('Do a signmaking.', []), ('Make a signmaking.', []), ('Perform a signmaking.', []), ('Give it a signmaking.', []), ('Do a signmaking on the seam, wave hello.', []), ('Do a quick signmaking, wave hello.', []), ('Do not do a signmaking, wave hello.', ['wave()']), ('Never give it a signmaking, wave hello.', ['wave()']), ('Grab the signmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a signmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot signmaking pots, wave hello.', []), ('The robot signmaking cloth, wave hello.', []), ('The big robot signmaking pots, wave hello.', []), ('It signmaking pots, wave hello.', []), ('The red signmaking pots are red, wave hello.', ['wave()']), ('The signmaking pots are red, wave hello.', ['wave()']), ('The robot signmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or signmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or signmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or signmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or signmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, signmaking the wall.', [])])
def test_signmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
