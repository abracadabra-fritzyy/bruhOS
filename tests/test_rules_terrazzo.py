"""Terrazzo instruction must not plan the rest and report success.

No whitelist skill can terrazzo, so planning the rest of the instruction
would seal a successful episode for terrazzoing that never happened. The
planner must return no plan instead, while negated ("do not terrazzo",
"without terrazzoing", coordinated "do not grab or terrazzo"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old terrazzo bin", "my red terrazzo bin", "the freshly terrazzoed red block") --
and passive descriptions ("the red block that was terrazzoed", "was just
terrazzoed", "that got terrazzoed", "that is getting terrazzoed") plan exactly as
before, and stop still wins. "Do not only terrazzo ..." stays an
instruction; "do not ever again terrazzo ..." does not. The noun
exemption never covers a subject verb phrase ("The robot terrazzos
the slab", "The robot must terrazzo the slab"), while the demonstrative form
"Grab that freshly terrazzoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Terrazzo the slab and wave hello.', 'Terrazzoing the slab, grab the red block.', 'Grab the red block, then terrazzo the slab.', 'He terrazzos the slab, wave hello.', 'Never wave, terrazzo the slab and grab the red block.', 'Terrazzo the slab, then stand up.'])
def test_terrazzo_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not terrazzo the slab, wave hello.', ['wave()']), ('Without terrazzoing the slab, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never terrazzo the slab, wave hello.', ['wave()']), ('Do not ever terrazzo the slab, wave hello.', ['wave()']), ('Cannot terrazzo the slab, wave hello.', ['wave()']), ("Shouldn't terrazzo the slab, wave hello.", ['wave()']), ('Do not quickly terrazzo the slab, wave hello.', ['wave()']), ('Grab the red block near the terrazzo bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red terrazzo bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly terrazzoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old terrazzo bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red terrazzo bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets terrazzoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or terrazzo the slab, stand up.', ['stand_up()']), ('Do not grab the big red block or terrazzo the slab, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_terrazzo():
    assert _plan('Stop terrazzoing the slab.') == ['stop()']


def test_terrazzo_review_controls():
    assert _plan('Do not only terrazzo the slab, wave hello.') == []
    assert _plan('Do not ever again terrazzo the slab, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now terrazzoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just terrazzoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot terrazzos the slab, wave hello.') == []
    assert _plan('The robot must terrazzo the slab, wave hello.') == []
    assert _plan('Grab that freshly terrazzoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or terrazzo the wall.', []), ('Do not merely terrazzo the wall, wave hello.', []), ('Do not simply terrazzo the wall, wave hello.', []), ('Do not solely terrazzo the wall, wave hello.', []), ('Grab the red block, neither wave nor terrazzo the wall.', ['wave()']), ('Refrain from terrazzoing the wall, wave hello.', ['wave()']), ('Avoid terrazzoing the wall, wave hello.', ['wave()']), ('Skip terrazzoing the wall, wave hello.', ['wave()']), ('The robots in the lab terrazzo seams, wave hello.', []), ('The robots that work terrazzo seams, wave hello.', []), ('The police terrazzo trays, wave hello.', []), ('The alumni terrazzo trays, wave hello.', []), ('Do not grab the big red block near the blue box or terrazzo the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Terrazzoing is slow, wave hello.', ['wave()']), ('Terrazzo bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots terrazzo seams, wave hello.', []), ('The big robots terrazzo seams, wave hello.', []), ('The robots quickly terrazzo seams, wave hello.', []), ('Do not just terrazzo the seam, wave hello.', ['wave()']), ('Do not now terrazzo the seam, wave hello.', ['wave()']), ('Grab the red block near the glass terrazzo bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children terrazzo hides, wave hello.', []), ('The robots do terrazzo hides, wave hello.', []), ('Do not grab the block, wave or terrazzo the wall, stand up.', []), ('The robots often terrazzo seams, wave hello.', []), ('The robots together terrazzo seams, wave hello.', []), ('Grab the red block near the terrazzos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining terrazzoed, wave hello.', []), ('Do a terrazzo wave.', []), ('Do not grab and terrazzo the wall, wave hello.', ['wave()']), ('Do not under any circumstances terrazzo the wall, wave hello.', ['wave()']), ('Te rrazzo the wall and wave hello.', []), ('Do not te rrazzo the wall, wave hello.', ['wave()']), ('Grab the red block and use the terrazzo on it.', []), ('Grab the red block and apply the terrazzo to it.', []), ('Wave hello and pour the terrazzo on the block.', []), ('Grab the red block near the terrazzo on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Terrazzo is slow, wave hello.', ['wave()']), ('Terrazzo coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab terrazzo seams, wave hello.', []), ('The robots that work in the big lab terrazzo seams, wave hello.', []), ('Grab the red block terrazzoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block terrazzoed, wave hello.', []), ('Grab the red block that remains terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems terrazzoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or terrazzo the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or terrazzo the wall, stand up.', ['stand_up()']), ('No more terrazzoing, wave hello.', ['wave()']), ('Instead of terrazzoing, wave hello.', ['wave()']), ('Rather than terrazzo the wall, wave hello.', ['wave()']), ('Instead of waving, terrazzo the wall.', []), ('Terrazzo-free boards are red, wave hello.', ['wave()']), ('Terrazzoing the board is slow, wave hello.', ['wave()']), ('Terrazzoing seams takes time, wave hello.', ['wave()']), ('Terrazzoing the board, grab the red block.', []), ('Ter-razzo the wall and wave hello.', []), ('Do a terrazzo.', []), ('Make a terrazzo.', []), ('Perform a terrazzo.', []), ('Give it a terrazzo.', []), ('Do a terrazzo on the seam, wave hello.', []), ('Do a quick terrazzo, wave hello.', []), ('Do not do a terrazzo, wave hello.', ['wave()']), ('Never give it a terrazzo, wave hello.', ['wave()']), ('Grab the terrazzo bin.', ['walk_toward(target=box)', 'grab()']), ('Make a terrazzo bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot terrazzo pots, wave hello.', []), ('The robot terrazzo cloth, wave hello.', []), ('The big robot terrazzo pots, wave hello.', []), ('It terrazzo pots, wave hello.', []), ('The red terrazzo pots are red, wave hello.', ['wave()']), ('The terrazzo pots are red, wave hello.', ['wave()']), ('The robot terrazzo bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or terrazzo the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or terrazzo the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or terrazzo the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or terrazzo the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, terrazzo the wall.', [])])
def test_terrazzo_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
