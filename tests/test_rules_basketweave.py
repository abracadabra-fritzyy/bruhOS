"""Basketweave instruction must not plan the rest and report success.

No whitelist skill can basketweave, so planning the rest of the instruction
would seal a successful episode for basketweaving that never happened. The
planner must return no plan instead, while negated ("do not basketweave",
"without basketweaving", coordinated "do not grab or basketweave"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old basketweave bin", "my red basketweave bin", "the freshly basketwoven red block") --
and passive descriptions ("the red block that was basketwoven", "was just
basketwoven", "that got basketwoven", "that is getting basketwoven") plan exactly as
before, and stop still wins. "Do not only basketweave ..." stays an
instruction; "do not ever again basketweave ..." does not. The noun
exemption never covers a subject verb phrase ("The robot basketweaves
the cloth", "The robot must basketweave the cloth"), while the demonstrative form
"Grab that freshly basketwoven red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Basketweave the cloth and wave hello.', 'Basketweaving the cloth, grab the red block.', 'Grab the red block, then basketweave the cloth.', 'He basketweaves the cloth, wave hello.', 'Never wave, basketweave the cloth and grab the red block.', 'Basketweave the cloth, then stand up.'])
def test_basketweave_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not basketweave the cloth, wave hello.', ['wave()']), ('Without basketweaving the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never basketweave the cloth, wave hello.', ['wave()']), ('Do not ever basketweave the cloth, wave hello.', ['wave()']), ('Cannot basketweave the cloth, wave hello.', ['wave()']), ("Shouldn't basketweave the cloth, wave hello.", ['wave()']), ('Do not quickly basketweave the cloth, wave hello.', ['wave()']), ('Grab the red block near the basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly basketwoven red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets basketwoven every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or basketweave the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or basketweave the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_basketweave():
    assert _plan('Stop basketweaving the cloth.') == ['stop()']


def test_basketweave_review_controls():
    assert _plan('Do not only basketweave the cloth, wave hello.') == []
    assert _plan('Do not ever again basketweave the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now basketwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just basketwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot basketweaves the cloth, wave hello.') == []
    assert _plan('The robot must basketweave the cloth, wave hello.') == []
    assert _plan('Grab that freshly basketwoven red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or basketweave the wall.', []), ('Do not merely basketweave the wall, wave hello.', []), ('Do not simply basketweave the wall, wave hello.', []), ('Do not solely basketweave the wall, wave hello.', []), ('Grab the red block, neither wave nor basketweave the wall.', ['wave()']), ('Refrain from basketweaving the wall, wave hello.', ['wave()']), ('Avoid basketweaving the wall, wave hello.', ['wave()']), ('Skip basketweaving the wall, wave hello.', ['wave()']), ('The robots in the lab basketweave seams, wave hello.', []), ('The robots that work basketweave seams, wave hello.', []), ('The police basketweave trays, wave hello.', []), ('The alumni basketweave trays, wave hello.', []), ('Do not grab the big red block near the blue box or basketweave the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently basketwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Basketweaving is slow, wave hello.', ['wave()']), ('Basketweave bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots basketweave seams, wave hello.', []), ('The big robots basketweave seams, wave hello.', []), ('The robots quickly basketweave seams, wave hello.', []), ('Do not just basketweave the seam, wave hello.', ['wave()']), ('Do not now basketweave the seam, wave hello.', ['wave()']), ('Grab the red block near the glass basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children basketweave hides, wave hello.', []), ('The robots do basketweave hides, wave hello.', []), ('Do not grab the block, wave or basketweave the wall, stand up.', []), ('The robots often basketweave seams, wave hello.', []), ('The robots together basketweave seams, wave hello.', [])])
def test_basketweave_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or basketweave the wall.', []), ('Do not merely basketweave the wall, wave hello.', []), ('Do not simply basketweave the wall, wave hello.', []), ('Do not solely basketweave the wall, wave hello.', []), ('Do not grab or basketweave the wall, wave hello.', ['wave()']), ('Do not grab the big red block or basketweave the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor basketweave the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from basketweaving the wall, wave hello.', ['wave()']), ('Avoid basketweaving the wall, wave hello.', ['wave()']), ('Skip basketweaving the wall, wave hello.', ['wave()']), ('The robots in the lab basketweave seams, wave hello.', []), ('The robots that work basketweave seams, wave hello.', []), ('The police basketweave trays, wave hello.', []), ('The alumni basketweave trays, wave hello.', []), ('Do not grab the big red block near the blue box or basketweave the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly basketwove.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently basketwove.', ['walk_toward(target=red_block)', 'grab()']), ('Basketweaving is slow, wave hello.', ['wave()']), ('Basketweave bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the basketweaves.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining basketwove, wave hello.', []), ('Do a basketweave wave.', []), ('Do not grab and basketweave the wall, wave hello.', ['wave()']), ('Do not under any circumstances basketweave the wall, wave hello.', ['wave()']), ('Ba sketweave the wall and wave hello.', []), ('Do not ba sketweave the wall, wave hello.', ['wave()']), ('Grab the red block and use the basketweave on it.', []), ('Grab the red block and apply the basketweave to it.', []), ('Wave hello and pour the basketweave on the block.', []), ('Grab the red block near the basketweave on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Basketweave is slow, wave hello.', ['wave()']), ('Basketweave coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab basketweave seams, wave hello.', []), ('The robots that work in the big lab basketweave seams, wave hello.', []), ('Grab the red block basketwove yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block basketwove, wave hello.', []), ('Grab the red block that remains basketwove.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems basketwove.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or basketweave the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or basketweave the wall, stand up.', ['stand_up()']), ('No more basketweaving, wave hello.', ['wave()']), ('Instead of basketweaving, wave hello.', ['wave()']), ('Rather than basketweave the wall, wave hello.', ['wave()']), ('Instead of waving, basketweave the wall.', []), ('Basketweave-free boards are red, wave hello.', ['wave()']), ('Basketweaving the board is slow, wave hello.', ['wave()']), ('Basketweaving seams takes time, wave hello.', ['wave()']), ('Basketweaving the board, grab the red block.', []), ('Bas-ketweave the wall and wave hello.', []), ('Grab the red block basketwoven yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block basketwove yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block basketwoven, wave hello.', []), ('Get the red block basketwove, wave hello.', []), ('The robots basketweave seams, wave hello.', []), ('The big robots basketweave seams, wave hello.', []), ('The robots quickly basketweave seams, wave hello.', []), ('Do not just basketweave the seam, wave hello.', ['wave()']), ('Do not now basketweave the seam, wave hello.', ['wave()']), ('Grab the red block near the glass basketweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children basketweave hides, wave hello.', []), ('The robots do basketweave hides, wave hello.', []), ('Do not grab the block, wave or basketweave the wall, stand up.', []), ('The robots often basketweave seams, wave hello.', []), ('The robots together basketweave seams, wave hello.', [])])
def test_basketweave_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
