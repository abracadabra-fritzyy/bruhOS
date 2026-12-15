"""Puddle instruction must not plan the rest and report success.

No whitelist skill can puddle, so planning the rest of the instruction
would seal a successful episode for puddling that never happened. The
planner must return no plan instead, while negated ("do not puddle",
"without puddling", coordinated "do not grab or puddle"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old puddle bin", "my red puddle bin", "the freshly puddled red block") --
and passive descriptions ("the red block that was puddled", "was just
puddled", "that got puddled", "that is getting puddled") plan exactly as
before, and stop still wins. "Do not only puddle ..." stays an
instruction; "do not ever again puddle ..." does not. The noun
exemption never covers a subject verb phrase ("The robot puddles
the iron", "The robot must puddle the iron"), while the demonstrative form
"Grab that freshly puddled red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Puddle the iron and wave hello.', 'Puddling the iron, grab the red block.', 'Grab the red block, then puddle the iron.', 'He puddles the iron, wave hello.', 'Never wave, puddle the iron and grab the red block.', 'Puddle the iron, then stand up.'])
def test_puddle_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not puddle the iron, wave hello.', ['wave()']), ('Without puddling the iron, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never puddle the iron, wave hello.', ['wave()']), ('Do not ever puddle the iron, wave hello.', ['wave()']), ('Cannot puddle the iron, wave hello.', ['wave()']), ("Shouldn't puddle the iron, wave hello.", ['wave()']), ('Do not quickly puddle the iron, wave hello.', ['wave()']), ('Grab the red block near the puddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red puddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly puddled red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old puddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red puddle bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was puddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly puddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got puddled.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets puddled every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting puddled.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or puddle the iron, stand up.', ['stand_up()']), ('Do not grab the big red block or puddle the iron, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_puddle():
    assert _plan('Stop puddling the iron.') == ['stop()']


def test_puddle_review_controls():
    assert _plan('Do not only puddle the iron, wave hello.') == []
    assert _plan('Do not ever again puddle the iron, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now puddled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just puddled.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot puddles the iron, wave hello.') == []
    assert _plan('The robot must puddle the iron, wave hello.') == []
    assert _plan('Grab that freshly puddled red block.') == ['walk_toward(target=red_block)', 'grab()']
