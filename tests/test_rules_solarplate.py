"""Solarplate instruction must not plan the rest and report success.

No whitelist skill can solarplate, so planning the rest of the instruction
would seal a successful episode for solarplating that never happened. The
planner must return no plan instead, while negated ("do not solarplate",
"without solarplating", coordinated "do not grab or solarplate"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old solarplate bin", "my red solarplate bin", "the freshly solarplated red block") --
and passive descriptions ("the red block that was solarplated", "was just
solarplated", "that got solarplated", "that is getting solarplated") plan exactly as
before, and stop still wins. "Do not only solarplate ..." stays an
instruction; "do not ever again solarplate ..." does not. The noun
exemption never covers a subject verb phrase ("The robot solarplates
the plate", "The robot must solarplate the plate"), while the demonstrative form
"Grab that freshly solarplated red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Solarplate the plate and wave hello.', 'Solarplating the plate, grab the red block.', 'Grab the red block, then solarplate the plate.', 'He solarplates the plate, wave hello.', 'Never wave, solarplate the plate and grab the red block.', 'Solarplate the plate, then stand up.'])
def test_solarplate_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not solarplate the plate, wave hello.', ['wave()']), ('Without solarplating the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never solarplate the plate, wave hello.', ['wave()']), ('Do not ever solarplate the plate, wave hello.', ['wave()']), ('Cannot solarplate the plate, wave hello.', ['wave()']), ("Shouldn't solarplate the plate, wave hello.", ['wave()']), ('Do not quickly solarplate the plate, wave hello.', ['wave()']), ('Grab the red block near the solarplate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red solarplate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly solarplated red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old solarplate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red solarplate bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets solarplated every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or solarplate the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or solarplate the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_solarplate():
    assert _plan('Stop solarplating the plate.') == ['stop()']


def test_solarplate_review_controls():
    assert _plan('Do not only solarplate the plate, wave hello.') == []
    assert _plan('Do not ever again solarplate the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now solarplated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just solarplated.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot solarplates the plate, wave hello.') == []
    assert _plan('The robot must solarplate the plate, wave hello.') == []
    assert _plan('Grab that freshly solarplated red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or solarplate the wall.', []), ('Do not merely solarplate the wall, wave hello.', []), ('Do not simply solarplate the wall, wave hello.', []), ('Do not solely solarplate the wall, wave hello.', []), ('Grab the red block, neither wave nor solarplate the wall.', ['wave()']), ('Refrain from solarplating the wall, wave hello.', ['wave()']), ('Avoid solarplating the wall, wave hello.', ['wave()']), ('Skip solarplating the wall, wave hello.', ['wave()']), ('The robots in the lab solarplate seams, wave hello.', []), ('The robots that work solarplate seams, wave hello.', []), ('The police solarplate trays, wave hello.', []), ('The alumni solarplate trays, wave hello.', []), ('Do not grab the big red block near the blue box or solarplate the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Solarplating is slow, wave hello.', ['wave()']), ('Solarplate bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots solarplate seams, wave hello.', []), ('The big robots solarplate seams, wave hello.', []), ('The robots quickly solarplate seams, wave hello.', []), ('Do not just solarplate the seam, wave hello.', ['wave()']), ('Do not now solarplate the seam, wave hello.', ['wave()']), ('Grab the red block near the glass solarplate bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children solarplate hides, wave hello.', []), ('The robots do solarplate hides, wave hello.', []), ('Do not grab the block, wave or solarplate the wall, stand up.', []), ('The robots often solarplate seams, wave hello.', []), ('The robots together solarplate seams, wave hello.', []), ('Grab the red block near the solarplates.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining solarplated, wave hello.', []), ('Do a solarplate wave.', []), ('Do not grab and solarplate the wall, wave hello.', ['wave()']), ('Do not under any circumstances solarplate the wall, wave hello.', ['wave()']), ('So larplate the wall and wave hello.', []), ('Do not so larplate the wall, wave hello.', ['wave()']), ('Grab the red block and use the solarplate on it.', []), ('Grab the red block and apply the solarplate to it.', []), ('Wave hello and pour the solarplate on the block.', []), ('Grab the red block near the solarplate on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Solarplate is slow, wave hello.', ['wave()']), ('Solarplate coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab solarplate seams, wave hello.', []), ('The robots that work in the big lab solarplate seams, wave hello.', []), ('Grab the red block solarplated yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block solarplated, wave hello.', []), ('Grab the red block that remains solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems solarplated.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or solarplate the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or solarplate the wall, stand up.', ['stand_up()']), ('No more solarplating, wave hello.', ['wave()']), ('Instead of solarplating, wave hello.', ['wave()']), ('Rather than solarplate the wall, wave hello.', ['wave()']), ('Instead of waving, solarplate the wall.', []), ('Solarplate-free boards are red, wave hello.', ['wave()']), ('Solarplating the board is slow, wave hello.', ['wave()']), ('Solarplating seams takes time, wave hello.', ['wave()']), ('Solarplating the board, grab the red block.', []), ('Sol-arplate the wall and wave hello.', []), ('Do a solarplate.', []), ('Make a solarplate.', []), ('Perform a solarplate.', []), ('Give it a solarplate.', []), ('Do a solarplate on the seam, wave hello.', []), ('Do a quick solarplate, wave hello.', []), ('Do not do a solarplate, wave hello.', ['wave()']), ('Never give it a solarplate, wave hello.', ['wave()']), ('Grab the solarplate bin.', ['walk_toward(target=box)', 'grab()']), ('Make a solarplate bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot solarplate pots, wave hello.', []), ('The robot solarplate cloth, wave hello.', []), ('The big robot solarplate pots, wave hello.', []), ('It solarplate pots, wave hello.', []), ('The red solarplate pots are red, wave hello.', ['wave()']), ('The solarplate pots are red, wave hello.', ['wave()']), ('The robot solarplate bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or solarplate the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or solarplate the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or solarplate the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or solarplate the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, solarplate the wall.', [])])
def test_solarplate_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
