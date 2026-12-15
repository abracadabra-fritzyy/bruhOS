"""Marver instruction must not plan the rest and report success.

No whitelist skill can marver, so planning the rest of the instruction
would seal a successful episode for marvering that never happened. The
planner must return no plan instead, while negated ("do not marver",
"without marvering", coordinated "do not grab or marver"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old marver bin", "my red marver bin", "the freshly marvered red block") --
and passive descriptions ("the red block that was marvered", "was just
marvered", "that got marvered", "that is getting marvered") plan exactly as
before, and stop still wins. "Do not only marver ..." stays an
instruction; "do not ever again marver ..." does not. The noun
exemption never covers a subject verb phrase ("The robot marvers
the glass", "The robot must marver the glass"), while the demonstrative form
"Grab that freshly marvered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Marver the glass and wave hello.', 'Marvering the glass, grab the red block.', 'Grab the red block, then marver the glass.', 'He marvers the glass, wave hello.', 'Never wave, marver the glass and grab the red block.', 'Marver the glass, then stand up.'])
def test_marver_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not marver the glass, wave hello.', ['wave()']), ('Without marvering the glass, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never marver the glass, wave hello.', ['wave()']), ('Do not ever marver the glass, wave hello.', ['wave()']), ('Cannot marver the glass, wave hello.', ['wave()']), ("Shouldn't marver the glass, wave hello.", ['wave()']), ('Do not quickly marver the glass, wave hello.', ['wave()']), ('Grab the red block near the marver bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red marver bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly marvered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old marver bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red marver bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was marvered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly marvered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got marvered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets marvered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting marvered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or marver the glass, stand up.', ['stand_up()']), ('Do not grab the big red block or marver the glass, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_marver():
    assert _plan('Stop marvering the glass.') == ['stop()']


def test_marver_review_controls():
    assert _plan('Do not only marver the glass, wave hello.') == []
    assert _plan('Do not ever again marver the glass, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now marvered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just marvered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot marvers the glass, wave hello.') == []
    assert _plan('The robot must marver the glass, wave hello.') == []
    assert _plan('Grab that freshly marvered red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or marver the wall.', []), ('Do not merely marver the wall, wave hello.', []), ('Do not simply marver the wall, wave hello.', []), ('Do not grab or marver the wall, wave hello.', ['wave()']), ('Do not grab the big red block or marver the wall, wave hello.', ['wave()']), ('The robots marver seams, wave hello.', []), ('The big robots marver seams, wave hello.', []), ('The robots quickly marver seams, wave hello.', []), ('Do not just marver the seam, wave hello.', ['wave()']), ('Do not now marver the seam, wave hello.', ['wave()']), ('Grab the red block near the glass marver bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_marver_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
