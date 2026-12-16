"""Artmaking instruction must not plan the rest and report success.

No whitelist skill can artmaking, so planning the rest of the instruction
would seal a successful episode for artmakinging that never happened. The
planner must return no plan instead, while negated ("do not artmaking",
"without artmakinging", coordinated "do not grab or artmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old artmaking bin", "my red artmaking bin", "the freshly artmakinged red block") --
and passive descriptions ("the red block that was artmakinged", "was just
artmakinged", "that got artmakinged", "that is getting artmakinged") plan exactly as
before, and stop still wins. "Do not only artmaking ..." stays an
instruction; "do not ever again artmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot artmakings
the mural", "The robot must artmaking the mural"), while the demonstrative form
"Grab that freshly artmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Artmaking the mural and wave hello.', 'Artmakinging the mural, grab the red block.', 'Grab the red block, then artmaking the mural.', 'He artmakings the mural, wave hello.', 'Never wave, artmaking the mural and grab the red block.', 'Artmaking the mural, then stand up.'])
def test_artmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not artmaking the mural, wave hello.', ['wave()']), ('Without artmakinging the mural, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never artmaking the mural, wave hello.', ['wave()']), ('Do not ever artmaking the mural, wave hello.', ['wave()']), ('Cannot artmaking the mural, wave hello.', ['wave()']), ("Shouldn't artmaking the mural, wave hello.", ['wave()']), ('Do not quickly artmaking the mural, wave hello.', ['wave()']), ('Grab the red block near the artmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red artmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly artmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old artmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red artmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets artmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or artmaking the mural, stand up.', ['stand_up()']), ('Do not grab the big red block or artmaking the mural, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_artmaking():
    assert _plan('Stop artmakinging the mural.') == ['stop()']


def test_artmaking_review_controls():
    assert _plan('Do not only artmaking the mural, wave hello.') == []
    assert _plan('Do not ever again artmaking the mural, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now artmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just artmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot artmakings the mural, wave hello.') == []
    assert _plan('The robot must artmaking the mural, wave hello.') == []
    assert _plan('Grab that freshly artmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or artmaking the wall.', []), ('Do not merely artmaking the wall, wave hello.', []), ('Do not simply artmaking the wall, wave hello.', []), ('Do not solely artmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor artmaking the wall.', ['wave()']), ('Refrain from artmakinging the wall, wave hello.', ['wave()']), ('Avoid artmakinging the wall, wave hello.', ['wave()']), ('Skip artmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab artmaking seams, wave hello.', []), ('The robots that work artmaking seams, wave hello.', []), ('The police artmaking trays, wave hello.', []), ('The alumni artmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or artmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Artmakinging is slow, wave hello.', ['wave()']), ('Artmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots artmaking seams, wave hello.', []), ('The big robots artmaking seams, wave hello.', []), ('The robots quickly artmaking seams, wave hello.', []), ('Do not just artmaking the seam, wave hello.', ['wave()']), ('Do not now artmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass artmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children artmaking hides, wave hello.', []), ('The robots do artmaking hides, wave hello.', []), ('Do not grab the block, wave or artmaking the wall, stand up.', []), ('The robots often artmaking seams, wave hello.', []), ('The robots together artmaking seams, wave hello.', []), ('Grab the red block near the artmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining artmakinged, wave hello.', []), ('Do a artmaking wave.', []), ('Do not grab and artmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances artmaking the wall, wave hello.', ['wave()']), ('Ar tmaking the wall and wave hello.', []), ('Do not ar tmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the artmaking on it.', []), ('Grab the red block and apply the artmaking to it.', []), ('Wave hello and pour the artmaking on the block.', []), ('Grab the red block near the artmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Artmaking is slow, wave hello.', ['wave()']), ('Artmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab artmaking seams, wave hello.', []), ('The robots that work in the big lab artmaking seams, wave hello.', []), ('Grab the red block artmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block artmakinged, wave hello.', []), ('Grab the red block that remains artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems artmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or artmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or artmaking the wall, stand up.', ['stand_up()']), ('No more artmakinging, wave hello.', ['wave()']), ('Instead of artmakinging, wave hello.', ['wave()']), ('Rather than artmaking the wall, wave hello.', ['wave()']), ('Instead of waving, artmaking the wall.', []), ('Artmaking-free boards are red, wave hello.', ['wave()']), ('Artmakinging the board is slow, wave hello.', ['wave()']), ('Artmakinging seams takes time, wave hello.', ['wave()']), ('Artmakinging the board, grab the red block.', []), ('Art-making the wall and wave hello.', []), ('Do a artmaking.', []), ('Make a artmaking.', []), ('Perform a artmaking.', []), ('Give it a artmaking.', []), ('Do a artmaking on the seam, wave hello.', []), ('Do a quick artmaking, wave hello.', []), ('Do not do a artmaking, wave hello.', ['wave()']), ('Never give it a artmaking, wave hello.', ['wave()']), ('Grab the artmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a artmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot artmaking pots, wave hello.', []), ('The robot artmaking cloth, wave hello.', []), ('The big robot artmaking pots, wave hello.', []), ('It artmaking pots, wave hello.', []), ('The red artmaking pots are red, wave hello.', ['wave()']), ('The artmaking pots are red, wave hello.', ['wave()']), ('The robot artmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or artmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or artmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or artmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or artmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, artmaking the wall.', [])])
def test_artmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
