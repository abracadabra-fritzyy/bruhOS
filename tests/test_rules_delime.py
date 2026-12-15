"""Delime instruction must not plan the rest and report success.

No whitelist skill can delime, so planning the rest of the instruction
would seal a successful episode for deliming that never happened. The
planner must return no plan instead, while negated ("do not delime",
"without deliming", coordinated "do not grab or delime"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old delime bin", "my red delime bin", "the freshly delimed red block") --
and passive descriptions ("the red block that was delimed", "was just
delimed", "that got delimed", "that is getting delimed") plan exactly as
before, and stop still wins. "Do not only delime ..." stays an
instruction; "do not ever again delime ..." does not. The noun
exemption never covers a subject verb phrase ("The robot delimes
the hide", "The robot must delime the hide"), while the demonstrative form
"Grab that freshly delimed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Delime the hide and wave hello.', 'Deliming the hide, grab the red block.', 'Grab the red block, then delime the hide.', 'He delimes the hide, wave hello.', 'Never wave, delime the hide and grab the red block.', 'Delime the hide, then stand up.'])
def test_delime_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not delime the hide, wave hello.', ['wave()']), ('Without deliming the hide, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never delime the hide, wave hello.', ['wave()']), ('Do not ever delime the hide, wave hello.', ['wave()']), ('Cannot delime the hide, wave hello.', ['wave()']), ("Shouldn't delime the hide, wave hello.", ['wave()']), ('Do not quickly delime the hide, wave hello.', ['wave()']), ('Grab the red block near the delime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red delime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly delimed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old delime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red delime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was delimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly delimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got delimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets delimed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting delimed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or delime the hide, stand up.', ['stand_up()']), ('Do not grab the big red block or delime the hide, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_delime():
    assert _plan('Stop deliming the hide.') == ['stop()']


def test_delime_review_controls():
    assert _plan('Do not only delime the hide, wave hello.') == []
    assert _plan('Do not ever again delime the hide, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now delimed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just delimed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot delimes the hide, wave hello.') == []
    assert _plan('The robot must delime the hide, wave hello.') == []
    assert _plan('Grab that freshly delimed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or delime the wall.', []), ('Do not merely delime the wall, wave hello.', []), ('Do not simply delime the wall, wave hello.', []), ('Do not grab or delime the wall, wave hello.', ['wave()']), ('Do not grab the big red block or delime the wall, wave hello.', ['wave()']), ('The robots delime seams, wave hello.', []), ('The big robots delime seams, wave hello.', []), ('The robots quickly delime seams, wave hello.', []), ('Do not just delime the seam, wave hello.', ['wave()']), ('Do not now delime the seam, wave hello.', ['wave()']), ('Grab the red block near the glass delime bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children delime hides, wave hello.', []), ('The robots do delime hides, wave hello.', []), ('Do not grab the block, wave or delime the wall, stand up.', [])])
def test_delime_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
