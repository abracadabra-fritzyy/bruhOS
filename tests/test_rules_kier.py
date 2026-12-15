"""Kier instruction must not plan the rest and report success.

No whitelist skill can kier, so planning the rest of the instruction
would seal a successful episode for kiering that never happened. The
planner must return no plan instead, while negated ("do not kier",
"without kiering", coordinated "do not grab or kier"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old kier bin", "my red kier bin", "the freshly kiered red block") --
and passive descriptions ("the red block that was kiered", "was just
kiered", "that got kiered", "that is getting kiered") plan exactly as
before, and stop still wins. "Do not only kier ..." stays an
instruction; "do not ever again kier ..." does not. The noun
exemption never covers a subject verb phrase ("The robot kiers
the cloth", "The robot must kier the cloth"), while the demonstrative form
"Grab that freshly kiered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Kier the cloth and wave hello.', 'Kiering the cloth, grab the red block.', 'Grab the red block, then kier the cloth.', 'He kiers the cloth, wave hello.', 'Never wave, kier the cloth and grab the red block.', 'Kier the cloth, then stand up.'])
def test_kier_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not kier the cloth, wave hello.', ['wave()']), ('Without kiering the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never kier the cloth, wave hello.', ['wave()']), ('Do not ever kier the cloth, wave hello.', ['wave()']), ('Cannot kier the cloth, wave hello.', ['wave()']), ("Shouldn't kier the cloth, wave hello.", ['wave()']), ('Do not quickly kier the cloth, wave hello.', ['wave()']), ('Grab the red block near the kier bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red kier bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly kiered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old kier bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red kier bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was kiered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly kiered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got kiered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets kiered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting kiered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or kier the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or kier the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_kier():
    assert _plan('Stop kiering the cloth.') == ['stop()']


def test_kier_review_controls():
    assert _plan('Do not only kier the cloth, wave hello.') == []
    assert _plan('Do not ever again kier the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now kiered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just kiered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot kiers the cloth, wave hello.') == []
    assert _plan('The robot must kier the cloth, wave hello.') == []
    assert _plan('Grab that freshly kiered red block.') == ['walk_toward(target=red_block)', 'grab()']
