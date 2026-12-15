"""Temari instruction must not plan the rest and report success.

No whitelist skill can temari, so planning the rest of the instruction
would seal a successful episode for temariing that never happened. The
planner must return no plan instead, while negated ("do not temari",
"without temariing", coordinated "do not grab or temari"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old temari bin", "my red temari bin", "the freshly temaried red block") --
and passive descriptions ("the red block that was temaried", "was just
temaried", "that got temaried", "that is getting temaried") plan exactly as
before, and stop still wins. "Do not only temari ..." stays an
instruction; "do not ever again temari ..." does not. The noun
exemption never covers a subject verb phrase ("The robot temaris
the sphere", "The robot must temari the sphere"), while the demonstrative form
"Grab that freshly temaried red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Temari the sphere and wave hello.', 'Temariing the sphere, grab the red block.', 'Grab the red block, then temari the sphere.', 'He temaris the sphere, wave hello.', 'Never wave, temari the sphere and grab the red block.', 'Temari the sphere, then stand up.'])
def test_temari_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not temari the sphere, wave hello.', ['wave()']), ('Without temariing the sphere, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never temari the sphere, wave hello.', ['wave()']), ('Do not ever temari the sphere, wave hello.', ['wave()']), ('Cannot temari the sphere, wave hello.', ['wave()']), ("Shouldn't temari the sphere, wave hello.", ['wave()']), ('Do not quickly temari the sphere, wave hello.', ['wave()']), ('Grab the red block near the temari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red temari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly temaried red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old temari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red temari bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets temaried every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or temari the sphere, stand up.', ['stand_up()']), ('Do not grab the big red block or temari the sphere, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_temari():
    assert _plan('Stop temariing the sphere.') == ['stop()']


def test_temari_review_controls():
    assert _plan('Do not only temari the sphere, wave hello.') == []
    assert _plan('Do not ever again temari the sphere, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now temaried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just temaried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot temaris the sphere, wave hello.') == []
    assert _plan('The robot must temari the sphere, wave hello.') == []
    assert _plan('Grab that freshly temaried red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or temari the wall.', []), ('Do not merely temari the wall, wave hello.', []), ('Do not simply temari the wall, wave hello.', []), ('Do not solely temari the wall, wave hello.', []), ('Grab the red block, neither wave nor temari the wall.', ['wave()']), ('Refrain from temariing the wall, wave hello.', ['wave()']), ('Avoid temariing the wall, wave hello.', ['wave()']), ('Skip temariing the wall, wave hello.', ['wave()']), ('The robots in the lab temari seams, wave hello.', []), ('The robots that work temari seams, wave hello.', []), ('The police temari trays, wave hello.', []), ('The alumni temari trays, wave hello.', []), ('Do not grab the big red block near the blue box or temari the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Temariing is slow, wave hello.', ['wave()']), ('Temari bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots temari seams, wave hello.', []), ('The big robots temari seams, wave hello.', []), ('The robots quickly temari seams, wave hello.', []), ('Do not just temari the seam, wave hello.', ['wave()']), ('Do not now temari the seam, wave hello.', ['wave()']), ('Grab the red block near the glass temari bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children temari hides, wave hello.', []), ('The robots do temari hides, wave hello.', []), ('Do not grab the block, wave or temari the wall, stand up.', []), ('The robots often temari seams, wave hello.', []), ('The robots together temari seams, wave hello.', []), ('Grab the red block near the temaris.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining temaried, wave hello.', []), ('Do a temari wave.', []), ('Do not grab and temari the wall, wave hello.', ['wave()']), ('Do not under any circumstances temari the wall, wave hello.', ['wave()']), ('Te mari the wall and wave hello.', []), ('Do not te mari the wall, wave hello.', ['wave()']), ('Grab the red block and use the temari on it.', []), ('Grab the red block and apply the temari to it.', []), ('Wave hello and pour the temari on the block.', []), ('Grab the red block near the temari on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Temari is slow, wave hello.', ['wave()']), ('Temari coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab temari seams, wave hello.', []), ('The robots that work in the big lab temari seams, wave hello.', []), ('Grab the red block temaried yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block temaried, wave hello.', []), ('Grab the red block that remains temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems temaried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or temari the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or temari the wall, stand up.', ['stand_up()']), ('No more temariing, wave hello.', ['wave()']), ('Instead of temariing, wave hello.', ['wave()']), ('Rather than temari the wall, wave hello.', ['wave()']), ('Instead of waving, temari the wall.', []), ('Temari-free boards are red, wave hello.', ['wave()']), ('Temariing the board is slow, wave hello.', ['wave()']), ('Temariing seams takes time, wave hello.', ['wave()']), ('Temariing the board, grab the red block.', []), ('Tem-ari the wall and wave hello.', []), ('Do a temari.', []), ('Make a temari.', []), ('Perform a temari.', []), ('Give it a temari.', []), ('Do a temari on the seam, wave hello.', []), ('Do a quick temari, wave hello.', []), ('Do not do a temari, wave hello.', ['wave()']), ('Never give it a temari, wave hello.', ['wave()']), ('Grab the temari bin.', ['walk_toward(target=box)', 'grab()']), ('Make a temari bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot temari pots, wave hello.', []), ('The robot temari cloth, wave hello.', []), ('The big robot temari pots, wave hello.', []), ('It temari pots, wave hello.', []), ('The red temari pots are red, wave hello.', ['wave()']), ('The temari pots are red, wave hello.', ['wave()']), ('The robot temari bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or temari the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or temari the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or temari the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or temari the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, temari the wall.', [])])
def test_temari_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
