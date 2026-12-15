"""Toymaking instruction must not plan the rest and report success.

No whitelist skill can toymaking, so planning the rest of the instruction
would seal a successful episode for toymakinging that never happened. The
planner must return no plan instead, while negated ("do not toymaking",
"without toymakinging", coordinated "do not grab or toymaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old toymaking bin", "my red toymaking bin", "the freshly toymakinged red block") --
and passive descriptions ("the red block that was toymakinged", "was just
toymakinged", "that got toymakinged", "that is getting toymakinged") plan exactly as
before, and stop still wins. "Do not only toymaking ..." stays an
instruction; "do not ever again toymaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot toymakings
the kite", "The robot must toymaking the kite"), while the demonstrative form
"Grab that freshly toymakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Toymaking the kite and wave hello.', 'Toymakinging the kite, grab the red block.', 'Grab the red block, then toymaking the kite.', 'He toymakings the kite, wave hello.', 'Never wave, toymaking the kite and grab the red block.', 'Toymaking the kite, then stand up.'])
def test_toymaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not toymaking the kite, wave hello.', ['wave()']), ('Without toymakinging the kite, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never toymaking the kite, wave hello.', ['wave()']), ('Do not ever toymaking the kite, wave hello.', ['wave()']), ('Cannot toymaking the kite, wave hello.', ['wave()']), ("Shouldn't toymaking the kite, wave hello.", ['wave()']), ('Do not quickly toymaking the kite, wave hello.', ['wave()']), ('Grab the red block near the toymaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red toymaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly toymakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old toymaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red toymaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets toymakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or toymaking the kite, stand up.', ['stand_up()']), ('Do not grab the big red block or toymaking the kite, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_toymaking():
    assert _plan('Stop toymakinging the kite.') == ['stop()']


def test_toymaking_review_controls():
    assert _plan('Do not only toymaking the kite, wave hello.') == []
    assert _plan('Do not ever again toymaking the kite, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now toymakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just toymakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot toymakings the kite, wave hello.') == []
    assert _plan('The robot must toymaking the kite, wave hello.') == []
    assert _plan('Grab that freshly toymakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or toymaking the wall.', []), ('Do not merely toymaking the wall, wave hello.', []), ('Do not simply toymaking the wall, wave hello.', []), ('Do not solely toymaking the wall, wave hello.', []), ('Grab the red block, neither wave nor toymaking the wall.', ['wave()']), ('Refrain from toymakinging the wall, wave hello.', ['wave()']), ('Avoid toymakinging the wall, wave hello.', ['wave()']), ('Skip toymakinging the wall, wave hello.', ['wave()']), ('The robots in the lab toymaking seams, wave hello.', []), ('The robots that work toymaking seams, wave hello.', []), ('The police toymaking trays, wave hello.', []), ('The alumni toymaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or toymaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Toymakinging is slow, wave hello.', ['wave()']), ('Toymaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots toymaking seams, wave hello.', []), ('The big robots toymaking seams, wave hello.', []), ('The robots quickly toymaking seams, wave hello.', []), ('Do not just toymaking the seam, wave hello.', ['wave()']), ('Do not now toymaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass toymaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children toymaking hides, wave hello.', []), ('The robots do toymaking hides, wave hello.', []), ('Do not grab the block, wave or toymaking the wall, stand up.', []), ('The robots often toymaking seams, wave hello.', []), ('The robots together toymaking seams, wave hello.', []), ('Grab the red block near the toymakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining toymakinged, wave hello.', []), ('Do a toymaking wave.', []), ('Do not grab and toymaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances toymaking the wall, wave hello.', ['wave()']), ('To ymaking the wall and wave hello.', []), ('Do not to ymaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the toymaking on it.', []), ('Grab the red block and apply the toymaking to it.', []), ('Wave hello and pour the toymaking on the block.', []), ('Grab the red block near the toymaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Toymaking is slow, wave hello.', ['wave()']), ('Toymaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab toymaking seams, wave hello.', []), ('The robots that work in the big lab toymaking seams, wave hello.', []), ('Grab the red block toymakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block toymakinged, wave hello.', []), ('Grab the red block that remains toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems toymakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or toymaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or toymaking the wall, stand up.', ['stand_up()']), ('No more toymakinging, wave hello.', ['wave()']), ('Instead of toymakinging, wave hello.', ['wave()']), ('Rather than toymaking the wall, wave hello.', ['wave()']), ('Instead of waving, toymaking the wall.', []), ('Toymaking-free boards are red, wave hello.', ['wave()']), ('Toymakinging the board is slow, wave hello.', ['wave()']), ('Toymakinging seams takes time, wave hello.', ['wave()']), ('Toymakinging the board, grab the red block.', []), ('Toy-making the wall and wave hello.', []), ('Do a toymaking.', []), ('Make a toymaking.', []), ('Perform a toymaking.', []), ('Give it a toymaking.', []), ('Do a toymaking on the seam, wave hello.', []), ('Do a quick toymaking, wave hello.', []), ('Do not do a toymaking, wave hello.', ['wave()']), ('Never give it a toymaking, wave hello.', ['wave()']), ('Grab the toymaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a toymaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot toymaking pots, wave hello.', []), ('The robot toymaking cloth, wave hello.', []), ('The big robot toymaking pots, wave hello.', []), ('It toymaking pots, wave hello.', []), ('The red toymaking pots are red, wave hello.', ['wave()']), ('The toymaking pots are red, wave hello.', ['wave()']), ('The robot toymaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or toymaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or toymaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or toymaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or toymaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, toymaking the wall.', [])])
def test_toymaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
