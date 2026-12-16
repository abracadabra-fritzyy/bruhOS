"""Glasscraft instruction must not plan the rest and report success.

No whitelist skill can glasscraft, so planning the rest of the instruction
would seal a successful episode for glasscrafting that never happened. The
planner must return no plan instead, while negated ("do not glasscraft",
"without glasscrafting", coordinated "do not grab or glasscraft"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old glasscraft bin", "my red glasscraft bin", "the freshly glasscrafted red block") --
and passive descriptions ("the red block that was glasscrafted", "was just
glasscrafted", "that got glasscrafted", "that is getting glasscrafted") plan exactly as
before, and stop still wins. "Do not only glasscraft ..." stays an
instruction; "do not ever again glasscraft ..." does not. The noun
exemption never covers a subject verb phrase ("The robot glasscrafts
the vase", "The robot must glasscraft the vase"), while the demonstrative form
"Grab that freshly glasscrafted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Glasscraft the vase and wave hello.', 'Glasscrafting the vase, grab the red block.', 'Grab the red block, then glasscraft the vase.', 'He glasscrafts the vase, wave hello.', 'Never wave, glasscraft the vase and grab the red block.', 'Glasscraft the vase, then stand up.'])
def test_glasscraft_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not glasscraft the vase, wave hello.', ['wave()']), ('Without glasscrafting the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never glasscraft the vase, wave hello.', ['wave()']), ('Do not ever glasscraft the vase, wave hello.', ['wave()']), ('Cannot glasscraft the vase, wave hello.', ['wave()']), ("Shouldn't glasscraft the vase, wave hello.", ['wave()']), ('Do not quickly glasscraft the vase, wave hello.', ['wave()']), ('Grab the red block near the glasscraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red glasscraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly glasscrafted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old glasscraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red glasscraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets glasscrafted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or glasscraft the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or glasscraft the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_glasscraft():
    assert _plan('Stop glasscrafting the vase.') == ['stop()']


def test_glasscraft_review_controls():
    assert _plan('Do not only glasscraft the vase, wave hello.') == []
    assert _plan('Do not ever again glasscraft the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now glasscrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just glasscrafted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot glasscrafts the vase, wave hello.') == []
    assert _plan('The robot must glasscraft the vase, wave hello.') == []
    assert _plan('Grab that freshly glasscrafted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or glasscraft the wall.', []), ('Do not merely glasscraft the wall, wave hello.', []), ('Do not simply glasscraft the wall, wave hello.', []), ('Do not solely glasscraft the wall, wave hello.', []), ('Grab the red block, neither wave nor glasscraft the wall.', ['wave()']), ('Refrain from glasscrafting the wall, wave hello.', ['wave()']), ('Avoid glasscrafting the wall, wave hello.', ['wave()']), ('Skip glasscrafting the wall, wave hello.', ['wave()']), ('The robots in the lab glasscraft seams, wave hello.', []), ('The robots that work glasscraft seams, wave hello.', []), ('The police glasscraft trays, wave hello.', []), ('The alumni glasscraft trays, wave hello.', []), ('Do not grab the big red block near the blue box or glasscraft the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Glasscrafting is slow, wave hello.', ['wave()']), ('Glasscraft bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots glasscraft seams, wave hello.', []), ('The big robots glasscraft seams, wave hello.', []), ('The robots quickly glasscraft seams, wave hello.', []), ('Do not just glasscraft the seam, wave hello.', ['wave()']), ('Do not now glasscraft the seam, wave hello.', ['wave()']), ('Grab the red block near the glass glasscraft bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children glasscraft hides, wave hello.', []), ('The robots do glasscraft hides, wave hello.', []), ('Do not grab the block, wave or glasscraft the wall, stand up.', []), ('The robots often glasscraft seams, wave hello.', []), ('The robots together glasscraft seams, wave hello.', []), ('Grab the red block near the glasscrafts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining glasscrafted, wave hello.', []), ('Do a glasscraft wave.', []), ('Do not grab and glasscraft the wall, wave hello.', ['wave()']), ('Do not under any circumstances glasscraft the wall, wave hello.', ['wave()']), ('Gl asscraft the wall and wave hello.', []), ('Do not gl asscraft the wall, wave hello.', ['wave()']), ('Grab the red block and use the glasscraft on it.', []), ('Grab the red block and apply the glasscraft to it.', []), ('Wave hello and pour the glasscraft on the block.', []), ('Grab the red block near the glasscraft on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Glasscraft is slow, wave hello.', ['wave()']), ('Glasscraft coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab glasscraft seams, wave hello.', []), ('The robots that work in the big lab glasscraft seams, wave hello.', []), ('Grab the red block glasscrafted yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block glasscrafted, wave hello.', []), ('Grab the red block that remains glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems glasscrafted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or glasscraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or glasscraft the wall, stand up.', ['stand_up()']), ('No more glasscrafting, wave hello.', ['wave()']), ('Instead of glasscrafting, wave hello.', ['wave()']), ('Rather than glasscraft the wall, wave hello.', ['wave()']), ('Instead of waving, glasscraft the wall.', []), ('Glasscraft-free boards are red, wave hello.', ['wave()']), ('Glasscrafting the board is slow, wave hello.', ['wave()']), ('Glasscrafting seams takes time, wave hello.', ['wave()']), ('Glasscrafting the board, grab the red block.', []), ('Gla-sscraft the wall and wave hello.', []), ('Do a glasscraft.', []), ('Make a glasscraft.', []), ('Perform a glasscraft.', []), ('Give it a glasscraft.', []), ('Do a glasscraft on the seam, wave hello.', []), ('Do a quick glasscraft, wave hello.', []), ('Do not do a glasscraft, wave hello.', ['wave()']), ('Never give it a glasscraft, wave hello.', ['wave()']), ('Grab the glasscraft bin.', ['walk_toward(target=box)', 'grab()']), ('Make a glasscraft bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot glasscraft pots, wave hello.', []), ('The robot glasscraft cloth, wave hello.', []), ('The big robot glasscraft pots, wave hello.', []), ('It glasscraft pots, wave hello.', []), ('The red glasscraft pots are red, wave hello.', ['wave()']), ('The glasscraft pots are red, wave hello.', ['wave()']), ('The robot glasscraft bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or glasscraft the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or glasscraft the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or glasscraft the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or glasscraft the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, glasscraft the wall.', [])])
def test_glasscraft_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
