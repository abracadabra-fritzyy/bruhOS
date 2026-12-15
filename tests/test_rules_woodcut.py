"""Woodcut instruction must not plan the rest and report success.

No whitelist skill can woodcut, so planning the rest of the instruction
would seal a successful episode for woodcutting that never happened. The
planner must return no plan instead, while negated ("do not woodcut",
"without woodcutting", coordinated "do not grab or woodcut"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old woodcut bin", "my red woodcut bin", "the freshly woodcut red block") --
and passive descriptions ("the red block that was woodcut", "was just
woodcut", "that got woodcut", "that is getting woodcut") plan exactly as
before, and stop still wins. "Do not only woodcut ..." stays an
instruction; "do not ever again woodcut ..." does not. The noun
exemption never covers a subject verb phrase ("The robot woodcuts
the block", "The robot must woodcut the block"), while the demonstrative form
"Grab that freshly woodcut red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Woodcut the block and wave hello.', 'Woodcutting the block, grab the red block.', 'Grab the red block, then woodcut the block.', 'He woodcuts the block, wave hello.', 'Never wave, woodcut the block and grab the red block.', 'Woodcut the block, then stand up.'])
def test_woodcut_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not woodcut the block, wave hello.', ['wave()']), ('Without woodcutting the block, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never woodcut the block, wave hello.', ['wave()']), ('Do not ever woodcut the block, wave hello.', ['wave()']), ('Cannot woodcut the block, wave hello.', ['wave()']), ("Shouldn't woodcut the block, wave hello.", ['wave()']), ('Do not quickly woodcut the block, wave hello.', ['wave()']), ('Grab the red block near the woodcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red woodcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly woodcut red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old woodcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red woodcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets woodcut every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or woodcut the block, stand up.', ['stand_up()']), ('Do not grab the big red block or woodcut the block, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_woodcut():
    assert _plan('Stop woodcutting the block.') == ['stop()']


def test_woodcut_review_controls():
    assert _plan('Do not only woodcut the block, wave hello.') == []
    assert _plan('Do not ever again woodcut the block, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now woodcut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just woodcut.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot woodcuts the block, wave hello.') == []
    assert _plan('The robot must woodcut the block, wave hello.') == []
    assert _plan('Grab that freshly woodcut red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or woodcut the wall.', []), ('Do not merely woodcut the wall, wave hello.', []), ('Do not simply woodcut the wall, wave hello.', []), ('Do not solely woodcut the wall, wave hello.', []), ('Grab the red block, neither wave nor woodcut the wall.', ['wave()']), ('Refrain from woodcutting the wall, wave hello.', ['wave()']), ('Avoid woodcutting the wall, wave hello.', ['wave()']), ('Skip woodcutting the wall, wave hello.', ['wave()']), ('The robots in the lab woodcut seams, wave hello.', []), ('The robots that work woodcut seams, wave hello.', []), ('The police woodcut trays, wave hello.', []), ('The alumni woodcut trays, wave hello.', []), ('Do not grab the big red block near the blue box or woodcut the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently woodcut.', ['walk_toward(target=red_block)', 'grab()']), ('Woodcutting is slow, wave hello.', ['wave()']), ('Woodcut bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots woodcut seams, wave hello.', []), ('The big robots woodcut seams, wave hello.', []), ('The robots quickly woodcut seams, wave hello.', []), ('Do not just woodcut the seam, wave hello.', ['wave()']), ('Do not now woodcut the seam, wave hello.', ['wave()']), ('Grab the red block near the glass woodcut bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children woodcut hides, wave hello.', []), ('The robots do woodcut hides, wave hello.', []), ('Do not grab the block, wave or woodcut the wall, stand up.', []), ('The robots often woodcut seams, wave hello.', []), ('The robots together woodcut seams, wave hello.', [])])
def test_woodcut_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
