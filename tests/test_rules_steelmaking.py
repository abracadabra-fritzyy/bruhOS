"""Steelmaking instruction must not plan the rest and report success.

No whitelist skill can steelmaking, so planning the rest of the instruction
would seal a successful episode for steelmakinging that never happened. The
planner must return no plan instead, while negated ("do not steelmaking",
"without steelmakinging", coordinated "do not grab or steelmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old steelmaking bin", "my red steelmaking bin", "the freshly steelmakinged red block") --
and passive descriptions ("the red block that was steelmakinged", "was just
steelmakinged", "that got steelmakinged", "that is getting steelmakinged") plan exactly as
before, and stop still wins. "Do not only steelmaking ..." stays an
instruction; "do not ever again steelmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot steelmakings
the beam", "The robot must steelmaking the beam"), while the demonstrative form
"Grab that freshly steelmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Steelmaking the beam and wave hello.', 'Steelmakinging the beam, grab the red block.', 'Grab the red block, then steelmaking the beam.', 'He steelmakings the beam, wave hello.', 'Never wave, steelmaking the beam and grab the red block.', 'Steelmaking the beam, then stand up.'])
def test_steelmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not steelmaking the beam, wave hello.', ['wave()']), ('Without steelmakinging the beam, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never steelmaking the beam, wave hello.', ['wave()']), ('Do not ever steelmaking the beam, wave hello.', ['wave()']), ('Cannot steelmaking the beam, wave hello.', ['wave()']), ("Shouldn't steelmaking the beam, wave hello.", ['wave()']), ('Do not quickly steelmaking the beam, wave hello.', ['wave()']), ('Grab the red block near the steelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red steelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly steelmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old steelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red steelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets steelmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or steelmaking the beam, stand up.', ['stand_up()']), ('Do not grab the big red block or steelmaking the beam, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_steelmaking():
    assert _plan('Stop steelmakinging the beam.') == ['stop()']


def test_steelmaking_review_controls():
    assert _plan('Do not only steelmaking the beam, wave hello.') == []
    assert _plan('Do not ever again steelmaking the beam, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now steelmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just steelmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot steelmakings the beam, wave hello.') == []
    assert _plan('The robot must steelmaking the beam, wave hello.') == []
    assert _plan('Grab that freshly steelmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or steelmaking the wall.', []), ('Do not merely steelmaking the wall, wave hello.', []), ('Do not simply steelmaking the wall, wave hello.', []), ('Do not solely steelmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor steelmaking the wall.', ['wave()']), ('Refrain from steelmakinging the wall, wave hello.', ['wave()']), ('Avoid steelmakinging the wall, wave hello.', ['wave()']), ('Skip steelmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab steelmaking seams, wave hello.', []), ('The robots that work steelmaking seams, wave hello.', []), ('The police steelmaking trays, wave hello.', []), ('The alumni steelmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or steelmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Steelmakinging is slow, wave hello.', ['wave()']), ('Steelmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots steelmaking seams, wave hello.', []), ('The big robots steelmaking seams, wave hello.', []), ('The robots quickly steelmaking seams, wave hello.', []), ('Do not just steelmaking the seam, wave hello.', ['wave()']), ('Do not now steelmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass steelmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children steelmaking hides, wave hello.', []), ('The robots do steelmaking hides, wave hello.', []), ('Do not grab the block, wave or steelmaking the wall, stand up.', []), ('The robots often steelmaking seams, wave hello.', []), ('The robots together steelmaking seams, wave hello.', []), ('Grab the red block near the steelmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining steelmakinged, wave hello.', []), ('Do a steelmaking wave.', []), ('Do not grab and steelmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances steelmaking the wall, wave hello.', ['wave()']), ('St eelmaking the wall and wave hello.', []), ('Do not st eelmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the steelmaking on it.', []), ('Grab the red block and apply the steelmaking to it.', []), ('Wave hello and pour the steelmaking on the block.', []), ('Grab the red block near the steelmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Steelmaking is slow, wave hello.', ['wave()']), ('Steelmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab steelmaking seams, wave hello.', []), ('The robots that work in the big lab steelmaking seams, wave hello.', []), ('Grab the red block steelmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block steelmakinged, wave hello.', []), ('Grab the red block that remains steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems steelmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or steelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or steelmaking the wall, stand up.', ['stand_up()']), ('No more steelmakinging, wave hello.', ['wave()']), ('Instead of steelmakinging, wave hello.', ['wave()']), ('Rather than steelmaking the wall, wave hello.', ['wave()']), ('Instead of waving, steelmaking the wall.', []), ('Steelmaking-free boards are red, wave hello.', ['wave()']), ('Steelmakinging the board is slow, wave hello.', ['wave()']), ('Steelmakinging seams takes time, wave hello.', ['wave()']), ('Steelmakinging the board, grab the red block.', []), ('Ste-elmaking the wall and wave hello.', []), ('Do a steelmaking.', []), ('Make a steelmaking.', []), ('Perform a steelmaking.', []), ('Give it a steelmaking.', []), ('Do a steelmaking on the seam, wave hello.', []), ('Do a quick steelmaking, wave hello.', []), ('Do not do a steelmaking, wave hello.', ['wave()']), ('Never give it a steelmaking, wave hello.', ['wave()']), ('Grab the steelmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a steelmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot steelmaking pots, wave hello.', []), ('The robot steelmaking cloth, wave hello.', []), ('The big robot steelmaking pots, wave hello.', []), ('It steelmaking pots, wave hello.', []), ('The red steelmaking pots are red, wave hello.', ['wave()']), ('The steelmaking pots are red, wave hello.', ['wave()']), ('The robot steelmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or steelmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or steelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or steelmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or steelmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, steelmaking the wall.', [])])
def test_steelmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
