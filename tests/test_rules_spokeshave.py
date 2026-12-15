"""Spokeshave instruction must not plan the rest and report success.

No whitelist skill can spokeshave, so planning the rest of the instruction
would seal a successful episode for spokeshaving that never happened. The
planner must return no plan instead, while negated ("do not spokeshave",
"without spokeshaving", coordinated "do not grab or spokeshave"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old spokeshave bin", "my red spokeshave bin", "the freshly spokeshaved red block") --
and passive descriptions ("the red block that was spokeshaved", "was just
spokeshaved", "that got spokeshaved", "that is getting spokeshaved") plan exactly as
before, and stop still wins. "Do not only spokeshave ..." stays an
instruction; "do not ever again spokeshave ..." does not. The noun
exemption never covers a subject verb phrase ("The robot spokeshaves
the handle", "The robot must spokeshave the handle"), while the demonstrative form
"Grab that freshly spokeshaved red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Spokeshave the handle and wave hello.', 'Spokeshaving the handle, grab the red block.', 'Grab the red block, then spokeshave the handle.', 'He spokeshaves the handle, wave hello.', 'Never wave, spokeshave the handle and grab the red block.', 'Spokeshave the handle, then stand up.'])
def test_spokeshave_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not spokeshave the handle, wave hello.', ['wave()']), ('Without spokeshaving the handle, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never spokeshave the handle, wave hello.', ['wave()']), ('Do not ever spokeshave the handle, wave hello.', ['wave()']), ('Cannot spokeshave the handle, wave hello.', ['wave()']), ("Shouldn't spokeshave the handle, wave hello.", ['wave()']), ('Do not quickly spokeshave the handle, wave hello.', ['wave()']), ('Grab the red block near the spokeshave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red spokeshave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly spokeshaved red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old spokeshave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red spokeshave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets spokeshaved every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or spokeshave the handle, stand up.', ['stand_up()']), ('Do not grab the big red block or spokeshave the handle, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_spokeshave():
    assert _plan('Stop spokeshaving the handle.') == ['stop()']


def test_spokeshave_review_controls():
    assert _plan('Do not only spokeshave the handle, wave hello.') == []
    assert _plan('Do not ever again spokeshave the handle, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now spokeshaved.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just spokeshaved.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot spokeshaves the handle, wave hello.') == []
    assert _plan('The robot must spokeshave the handle, wave hello.') == []
    assert _plan('Grab that freshly spokeshaved red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or spokeshave the wall.', []), ('Do not merely spokeshave the wall, wave hello.', []), ('Do not simply spokeshave the wall, wave hello.', []), ('Do not solely spokeshave the wall, wave hello.', []), ('Grab the red block, neither wave nor spokeshave the wall.', ['wave()']), ('Refrain from spokeshaving the wall, wave hello.', ['wave()']), ('Avoid spokeshaving the wall, wave hello.', ['wave()']), ('Skip spokeshaving the wall, wave hello.', ['wave()']), ('The robots in the lab spokeshave seams, wave hello.', []), ('The robots that work spokeshave seams, wave hello.', []), ('The police spokeshave trays, wave hello.', []), ('The alumni spokeshave trays, wave hello.', []), ('Do not grab the big red block near the blue box or spokeshave the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently spokeshaved.', ['walk_toward(target=red_block)', 'grab()']), ('Spokeshaving is slow, wave hello.', ['wave()']), ('Spokeshave bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots spokeshave seams, wave hello.', []), ('The big robots spokeshave seams, wave hello.', []), ('The robots quickly spokeshave seams, wave hello.', []), ('Do not just spokeshave the seam, wave hello.', ['wave()']), ('Do not now spokeshave the seam, wave hello.', ['wave()']), ('Grab the red block near the glass spokeshave bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children spokeshave hides, wave hello.', []), ('The robots do spokeshave hides, wave hello.', []), ('Do not grab the block, wave or spokeshave the wall, stand up.', []), ('The robots often spokeshave seams, wave hello.', []), ('The robots together spokeshave seams, wave hello.', [])])
def test_spokeshave_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
