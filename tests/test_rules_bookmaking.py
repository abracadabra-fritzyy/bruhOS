"""Bookmaking instruction must not plan the rest and report success.

No whitelist skill can bookmaking, so planning the rest of the instruction
would seal a successful episode for bookmakinging that never happened. The
planner must return no plan instead, while negated ("do not bookmaking",
"without bookmakinging", coordinated "do not grab or bookmaking"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old bookmaking bin", "my red bookmaking bin", "the freshly bookmakinged red block") --
and passive descriptions ("the red block that was bookmakinged", "was just
bookmakinged", "that got bookmakinged", "that is getting bookmakinged") plan exactly as
before, and stop still wins. "Do not only bookmaking ..." stays an
instruction; "do not ever again bookmaking ..." does not. The noun
exemption never covers a subject verb phrase ("The robot bookmakings
the journal", "The robot must bookmaking the journal"), while the demonstrative form
"Grab that freshly bookmakinged red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Bookmaking the journal and wave hello.', 'Bookmakinging the journal, grab the red block.', 'Grab the red block, then bookmaking the journal.', 'He bookmakings the journal, wave hello.', 'Never wave, bookmaking the journal and grab the red block.', 'Bookmaking the journal, then stand up.'])
def test_bookmaking_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not bookmaking the journal, wave hello.', ['wave()']), ('Without bookmakinging the journal, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never bookmaking the journal, wave hello.', ['wave()']), ('Do not ever bookmaking the journal, wave hello.', ['wave()']), ('Cannot bookmaking the journal, wave hello.', ['wave()']), ("Shouldn't bookmaking the journal, wave hello.", ['wave()']), ('Do not quickly bookmaking the journal, wave hello.', ['wave()']), ('Grab the red block near the bookmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red bookmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly bookmakinged red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old bookmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red bookmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets bookmakinged every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or bookmaking the journal, stand up.', ['stand_up()']), ('Do not grab the big red block or bookmaking the journal, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_bookmaking():
    assert _plan('Stop bookmakinging the journal.') == ['stop()']


def test_bookmaking_review_controls():
    assert _plan('Do not only bookmaking the journal, wave hello.') == []
    assert _plan('Do not ever again bookmaking the journal, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now bookmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just bookmakinged.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot bookmakings the journal, wave hello.') == []
    assert _plan('The robot must bookmaking the journal, wave hello.') == []
    assert _plan('Grab that freshly bookmakinged red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or bookmaking the wall.', []), ('Do not merely bookmaking the wall, wave hello.', []), ('Do not simply bookmaking the wall, wave hello.', []), ('Do not solely bookmaking the wall, wave hello.', []), ('Grab the red block, neither wave nor bookmaking the wall.', ['wave()']), ('Refrain from bookmakinging the wall, wave hello.', ['wave()']), ('Avoid bookmakinging the wall, wave hello.', ['wave()']), ('Skip bookmakinging the wall, wave hello.', ['wave()']), ('The robots in the lab bookmaking seams, wave hello.', []), ('The robots that work bookmaking seams, wave hello.', []), ('The police bookmaking trays, wave hello.', []), ('The alumni bookmaking trays, wave hello.', []), ('Do not grab the big red block near the blue box or bookmaking the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Bookmakinging is slow, wave hello.', ['wave()']), ('Bookmaking bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots bookmaking seams, wave hello.', []), ('The big robots bookmaking seams, wave hello.', []), ('The robots quickly bookmaking seams, wave hello.', []), ('Do not just bookmaking the seam, wave hello.', ['wave()']), ('Do not now bookmaking the seam, wave hello.', ['wave()']), ('Grab the red block near the glass bookmaking bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children bookmaking hides, wave hello.', []), ('The robots do bookmaking hides, wave hello.', []), ('Do not grab the block, wave or bookmaking the wall, stand up.', []), ('The robots often bookmaking seams, wave hello.', []), ('The robots together bookmaking seams, wave hello.', []), ('Grab the red block near the bookmakings.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining bookmakinged, wave hello.', []), ('Do a bookmaking wave.', []), ('Do not grab and bookmaking the wall, wave hello.', ['wave()']), ('Do not under any circumstances bookmaking the wall, wave hello.', ['wave()']), ('Bo okmaking the wall and wave hello.', []), ('Do not bo okmaking the wall, wave hello.', ['wave()']), ('Grab the red block and use the bookmaking on it.', []), ('Grab the red block and apply the bookmaking to it.', []), ('Wave hello and pour the bookmaking on the block.', []), ('Grab the red block near the bookmaking on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Bookmaking is slow, wave hello.', ['wave()']), ('Bookmaking coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab bookmaking seams, wave hello.', []), ('The robots that work in the big lab bookmaking seams, wave hello.', []), ('Grab the red block bookmakinged yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block bookmakinged, wave hello.', []), ('Grab the red block that remains bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems bookmakinged.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or bookmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or bookmaking the wall, stand up.', ['stand_up()']), ('No more bookmakinging, wave hello.', ['wave()']), ('Instead of bookmakinging, wave hello.', ['wave()']), ('Rather than bookmaking the wall, wave hello.', ['wave()']), ('Instead of waving, bookmaking the wall.', []), ('Bookmaking-free boards are red, wave hello.', ['wave()']), ('Bookmakinging the board is slow, wave hello.', ['wave()']), ('Bookmakinging seams takes time, wave hello.', ['wave()']), ('Bookmakinging the board, grab the red block.', []), ('Boo-kmaking the wall and wave hello.', []), ('Do a bookmaking.', []), ('Make a bookmaking.', []), ('Perform a bookmaking.', []), ('Give it a bookmaking.', []), ('Do a bookmaking on the seam, wave hello.', []), ('Do a quick bookmaking, wave hello.', []), ('Do not do a bookmaking, wave hello.', ['wave()']), ('Never give it a bookmaking, wave hello.', ['wave()']), ('Grab the bookmaking bin.', ['walk_toward(target=box)', 'grab()']), ('Make a bookmaking bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot bookmaking pots, wave hello.', []), ('The robot bookmaking cloth, wave hello.', []), ('The big robot bookmaking pots, wave hello.', []), ('It bookmaking pots, wave hello.', []), ('The red bookmaking pots are red, wave hello.', ['wave()']), ('The bookmaking pots are red, wave hello.', ['wave()']), ('The robot bookmaking bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or bookmaking the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or bookmaking the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or bookmaking the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or bookmaking the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, bookmaking the wall.', [])])
def test_bookmaking_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
