"""Netmaking instruction must not plan the rest and report success.

No whitelist skill can netmaking, so planning the rest of the instruction
would seal a successful episode for netmakinging that never happened. The
planner must return no plan instead, while negated ("do not netmaking",
"without netmakinging", coordinated "do not grab or netmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old netmaking bin", "my red netmaking bin", "the freshly netmakinged red block") --
and passive descriptions ("the red block that was netmakinged", "was just
netmakinged", "that got netmakinged", "that is getting netmakinged") plan exactly as
before, and stop still wins. "Do not only netmaking ..." stays an
instruction; "do not ever again netmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot netmakings
the net", "The robot must netmaking the net"), while the demonstrative form
"Grab that freshly netmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Netmaking the net and wave hello.', 'Netmakinging the net, grab the red block.', 'Grab the red block, then netmaking the net.', 'He netmakings the net, wave hello.', 'Never wave, netmaking the net and grab the red block.', 'Netmaking the net, then stand up.'])
def test_netmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not netmaking the net, wave hello.', ['wave()']), ('Without netmakinging the net, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never netmaking the net, wave hello.', ['wave()']), ('Do not ever netmaking the net, wave hello.', ['wave()']), ('Cannot netmaking the net, wave hello.', ['wave()']), ("Shouldn't netmaking the net, wave hello.", ['wave()']), ('Do not quickly netmaking the net, wave hello.', ['wave()']), ('Grab the red block near the netmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red netmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly netmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old netmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red netmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets netmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or netmaking the net, stand up.', ['stand_up()']), ('Do not grab the big red block or netmaking the net, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_netmaking():
    assert _plan('Stop netmakinging the net.') == ['stop()']


def test_netmaking_review_controls():
    assert _plan('Do not only netmaking the net, wave hello.') == []
    assert _plan('Do not ever again netmaking the net, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now netmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just netmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot netmakings the net, wave hello.') == []
    assert _plan('The robot must netmaking the net, wave hello.') == []
    assert _plan('Grab that freshly netmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or netmaking the wall.', []), ('Do not merely netmaking the wall, wave hello.', []), ('Do not simply netmaking the wall, wave hello.', []), ('Do not solely netmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor netmaking the wall.', ['wave()']), ('Refrain from netmakinging the wall, wave hello.', ['wave()']), ('Avoid netmakinging the wall, wave hello.', ['wave()']), ('Skip netmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab netmaking seams, wave hello.', []), ('The robots that work netmaking seams, wave hello.', []), ('The police netmaking trays, wave hello.', []), ('The alumni netmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or netmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Netmakinging is slow, wave hello.', ['wave()']), ('Netmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots netmaking seams, wave hello.', []), ('The big robots netmaking seams, wave hello.', []), ('The robots quickly netmaking seams, wave hello.', []), ('Do not just netmaking the seam, wave hello.', ['wave()']), ('Do not now netmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass netmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children netmaking hides, wave hello.', []), ('The robots do netmaking hides, wave hello.', []), ('Do not grab the block, wave or netmaking the wall, stand up.', []), ('The robots often netmaking seams, wave hello.', []), ('The robots together netmaking seams, wave hello.', []), ('Grab the red block near the netmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining netmakinged, wave hello.', []), ('Do a netmaking wave.', []), ('Do not grab and netmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances netmaking the wall, wave hello.', ['wave()']), ('Ne tmaking the wall and wave hello.', []), ('Do not ne tmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the netmaking on it.', []), ('Grab the red block and apply the netmaking to it.', []), ('Wave hello and pour the netmaking on the block.', []), ('Grab the red block near the netmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Netmaking is slow, wave hello.', ['wave()']), ('Netmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab netmaking seams, wave hello.', []), ('The robots that work in the big lab netmaking seams, wave hello.', []), ('Grab the red block netmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block netmakinged, wave hello.', []), ('Grab the red block that remains netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems netmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or netmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or netmaking the wall, stand up.', ['stand_up()']), ('No more netmakinging, wave hello.', ['wave()']), ('Instead of netmakinging, wave hello.', ['wave()']), ('Rather than netmaking the wall, wave hello.', ['wave()']), ('Instead of waving, netmaking the wall.', []), ('Netmaking-free boards are red, wave hello.', ['wave()']), ('Netmakinging the board is slow, wave hello.', ['wave()']), ('Netmakinging seams takes time, wave hello.', ['wave()']), ('Netmakinging the board, grab the red block.', []), ('Net-making the wall and wave hello.', []), ('Do a netmaking.', []), ('Make a netmaking.', []), ('Perform a netmaking.', []), ('Give it a netmaking.', []), ('Do a netmaking on the seam, wave hello.', []), ('Do a quick netmaking, wave hello.', []), ('Do not do a netmaking, wave hello.', ['wave()']), ('Never give it a netmaking, wave hello.', ['wave()']), ('Grab the netmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a netmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot netmaking pots, wave hello.', []), ('The robot netmaking cloth, wave hello.', []), ('The big robot netmaking pots, wave hello.', []), ('It netmaking pots, wave hello.', []), ('The red netmaking pots are red, wave hello.', ['wave()']), ('The netmaking pots are red, wave hello.', ['wave()']), ('The robot netmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or netmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or netmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or netmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or netmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, netmaking the wall.', [])])
def test_netmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
