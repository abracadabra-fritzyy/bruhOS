"""Catchstitch instruction must not plan the rest and report success.

No whitelist skill can catchstitch, so planning the rest of the instruction
would seal a successful episode for catchstitching that never happened. The
planner must return no plan instead, while negated ("do not catchstitch",
"without catchstitching", coordinated "do not grab or catchstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old catchstitch bin", "my red catchstitch bin", "the freshly catchstitched red block") --
and passive descriptions ("the red block that was catchstitched", "was just
catchstitched", "that got catchstitched", "that is getting catchstitched") plan exactly as
before, and stop still wins. "Do not only catchstitch ..." stays an
instruction; "do not ever again catchstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot catchstitches
the hem", "The robot must catchstitch the hem"), while the demonstrative form
"Grab that freshly catchstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Catchstitch the hem and wave hello.', 'Catchstitching the hem, grab the red block.', 'Grab the red block, then catchstitch the hem.', 'He catchstitches the hem, wave hello.', 'Never wave, catchstitch the hem and grab the red block.', 'Catchstitch the hem, then stand up.'])
def test_catchstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not catchstitch the hem, wave hello.', ['wave()']), ('Without catchstitching the hem, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never catchstitch the hem, wave hello.', ['wave()']), ('Do not ever catchstitch the hem, wave hello.', ['wave()']), ('Cannot catchstitch the hem, wave hello.', ['wave()']), ("Shouldn't catchstitch the hem, wave hello.", ['wave()']), ('Do not quickly catchstitch the hem, wave hello.', ['wave()']), ('Grab the red block near the catchstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red catchstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly catchstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old catchstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red catchstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was catchstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly catchstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got catchstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets catchstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting catchstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or catchstitch the hem, stand up.', ['stand_up()']), ('Do not grab the big red block or catchstitch the hem, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_catchstitch():
    assert _plan('Stop catchstitching the hem.') == ['stop()']


def test_catchstitch_review_controls():
    assert _plan('Do not only catchstitch the hem, wave hello.') == []
    assert _plan('Do not ever again catchstitch the hem, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now catchstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just catchstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot catchstitches the hem, wave hello.') == []
    assert _plan('The robot must catchstitch the hem, wave hello.') == []
    assert _plan('Grab that freshly catchstitched red block.') == ['walk_toward(target=red_block)', 'grab()']
