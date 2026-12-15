"""Frit instruction must not plan the rest and report success.

No whitelist skill can frit, so planning the rest of the instruction
would seal a successful episode for fritting that never happened. The
planner must return no plan instead, while negated ("do not frit",
"without fritting", coordinated "do not grab or frit"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old frit bin", "my red frit bin", "the freshly fritted red block") --
and passive descriptions ("the red block that was fritted", "was just
fritted", "that got fritted", "that is getting fritted") plan exactly as
before, and stop still wins. "Do not only frit ..." stays an
instruction; "do not ever again frit ..." does not. The noun
exemption never covers a subject verb phrase ("The robot frits
the batch", "The robot must frit the batch"), while the demonstrative form
"Grab that freshly fritted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Frit the batch and wave hello.', 'Fritting the batch, grab the red block.', 'Grab the red block, then frit the batch.', 'He frits the batch, wave hello.', 'Never wave, frit the batch and grab the red block.', 'Frit the batch, then stand up.'])
def test_frit_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not frit the batch, wave hello.', ['wave()']), ('Without fritting the batch, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never frit the batch, wave hello.', ['wave()']), ('Do not ever frit the batch, wave hello.', ['wave()']), ('Cannot frit the batch, wave hello.', ['wave()']), ("Shouldn't frit the batch, wave hello.", ['wave()']), ('Do not quickly frit the batch, wave hello.', ['wave()']), ('Grab the red block near the frit bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red frit bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly fritted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old frit bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red frit bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was fritted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly fritted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got fritted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets fritted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting fritted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or frit the batch, stand up.', ['stand_up()']), ('Do not grab the big red block or frit the batch, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_frit():
    assert _plan('Stop fritting the batch.') == ['stop()']


def test_frit_review_controls():
    assert _plan('Do not only frit the batch, wave hello.') == []
    assert _plan('Do not ever again frit the batch, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now fritted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just fritted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot frits the batch, wave hello.') == []
    assert _plan('The robot must frit the batch, wave hello.') == []
    assert _plan('Grab that freshly fritted red block.') == ['walk_toward(target=red_block)', 'grab()']
