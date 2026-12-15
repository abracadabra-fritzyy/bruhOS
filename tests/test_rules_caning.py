"""Caning instruction must not plan the rest and report success.

No whitelist skill can caning, so planning the rest of the instruction
would seal a successful episode for caninging that never happened. The
planner must return no plan instead, while negated ("do not caning",
"without caninging", coordinated "do not grab or caning"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old caning bin", "my red caning bin", "the freshly caninged red block") --
and passive descriptions ("the red block that was caninged", "was just
caninged", "that got caninged", "that is getting caninged") plan exactly as
before, and stop still wins. "Do not only caning ..." stays an
instruction; "do not ever again caning ..." does not. The noun
exemption never covers a subject verb phrase ("The robot canings
the chair", "The robot must caning the chair"), while the demonstrative form
"Grab that freshly caninged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Caning the chair and wave hello.', 'Caninging the chair, grab the red block.', 'Grab the red block, then caning the chair.', 'He canings the chair, wave hello.', 'Never wave, caning the chair and grab the red block.', 'Caning the chair, then stand up.'])
def test_caning_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not caning the chair, wave hello.', ['wave()']), ('Without caninging the chair, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never caning the chair, wave hello.', ['wave()']), ('Do not ever caning the chair, wave hello.', ['wave()']), ('Cannot caning the chair, wave hello.', ['wave()']), ("Shouldn't caning the chair, wave hello.", ['wave()']), ('Do not quickly caning the chair, wave hello.', ['wave()']), ('Grab the red block near the caning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red caning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly caninged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old caning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red caning bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets caninged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or caning the chair, stand up.', ['stand_up()']), ('Do not grab the big red block or caning the chair, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_caning():
    assert _plan('Stop caninging the chair.') == ['stop()']


def test_caning_review_controls():
    assert _plan('Do not only caning the chair, wave hello.') == []
    assert _plan('Do not ever again caning the chair, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now caninged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just caninged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot canings the chair, wave hello.') == []
    assert _plan('The robot must caning the chair, wave hello.') == []
    assert _plan('Grab that freshly caninged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or caning the wall.', []), ('Do not merely caning the wall, wave hello.', []), ('Do not simply caning the wall, wave hello.', []), ('Do not solely caning the wall, wave hello.', []), ('Grab the red block, neither wave nor caning the wall.', ['wave()']), ('Refrain from caninging the wall, wave hello.', ['wave()']), ('Avoid caninging the wall, wave hello.', ['wave()']), ('Skip caninging the wall, wave hello.', ['wave()']), ('The robots in the lab caning seams, wave hello.', []), ('The robots that work caning seams, wave hello.', []), ('The police caning trays, wave hello.', []), ('The alumni caning trays, wave hello.', []), ('Do not grab the big red block near the blue box or caning the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Caninging is slow, wave hello.', ['wave()']), ('Caning bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots caning seams, wave hello.', []), ('The big robots caning seams, wave hello.', []), ('The robots quickly caning seams, wave hello.', []), ('Do not just caning the seam, wave hello.', ['wave()']), ('Do not now caning the seam, wave hello.', ['wave()']), ('Grab the red block near the glass caning bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children caning hides, wave hello.', []), ('The robots do caning hides, wave hello.', []), ('Do not grab the block, wave or caning the wall, stand up.', []), ('The robots often caning seams, wave hello.', []), ('The robots together caning seams, wave hello.', []), ('Grab the red block near the canings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining caninged, wave hello.', []), ('Do a caning wave.', []), ('Do not grab and caning the wall, wave hello.', ['wave()']), ('Do not under any circumstances caning the wall, wave hello.', ['wave()']), ('Ca ning the wall and wave hello.', []), ('Do not ca ning the wall, wave hello.', ['wave()']), ('Grab the red block and use the caning on it.', []), ('Grab the red block and apply the caning to it.', []), ('Wave hello and pour the caning on the block.', []), ('Grab the red block near the caning on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Caning is slow, wave hello.', ['wave()']), ('Caning coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab caning seams, wave hello.', []), ('The robots that work in the big lab caning seams, wave hello.', []), ('Grab the red block caninged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block caninged, wave hello.', []), ('Grab the red block that remains caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems caninged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or caning the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or caning the wall, stand up.', ['stand_up()']), ('No more caninging, wave hello.', ['wave()']), ('Instead of caninging, wave hello.', ['wave()']), ('Rather than caning the wall, wave hello.', ['wave()']), ('Instead of waving, caning the wall.', []), ('Caning-free boards are red, wave hello.', ['wave()']), ('Caninging the board is slow, wave hello.', ['wave()']), ('Caninging seams takes time, wave hello.', ['wave()']), ('Caninging the board, grab the red block.', []), ('Can-ing the wall and wave hello.', []), ('Do a caning.', []), ('Make a caning.', []), ('Perform a caning.', []), ('Give it a caning.', []), ('Do a caning on the seam, wave hello.', []), ('Do a quick caning, wave hello.', []), ('Do not do a caning, wave hello.', ['wave()']), ('Never give it a caning, wave hello.', ['wave()']), ('Grab the caning bin.', ['walk_toward(target=box)', 'grab()']), ('Make a caning bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot caning pots, wave hello.', []), ('The robot caning cloth, wave hello.', []), ('The big robot caning pots, wave hello.', []), ('It caning pots, wave hello.', []), ('The red caning pots are red, wave hello.', ['wave()']), ('The caning pots are red, wave hello.', ['wave()']), ('The robot caning bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or caning the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or caning the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or caning the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or caning the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, caning the wall.', [])])
def test_caning_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
