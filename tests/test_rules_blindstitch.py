"""Blindstitch instruction must not plan the rest and report success.

No whitelist skill can blindstitch, so planning the rest of the instruction
would seal a successful episode for blindstitching that never happened. The
planner must return no plan instead, while negated ("do not blindstitch",
"without blindstitching", coordinated "do not grab or blindstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old blindstitch bin", "my red blindstitch bin", "the freshly blindstitched red block") --
and passive descriptions ("the red block that was blindstitched", "was just
blindstitched", "that got blindstitched", "that is getting blindstitched") plan exactly as
before, and stop still wins. "Do not only blindstitch ..." stays an
instruction; "do not ever again blindstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot blindstitches
the hem", "The robot must blindstitch the hem"), while the demonstrative form
"Grab that freshly blindstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Blindstitch the hem and wave hello.', 'Blindstitching the hem, grab the red block.', 'Grab the red block, then blindstitch the hem.', 'He blindstitches the hem, wave hello.', 'Never wave, blindstitch the hem and grab the red block.', 'Blindstitch the hem, then stand up.'])
def test_blindstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not blindstitch the hem, wave hello.', ['wave()']), ('Without blindstitching the hem, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never blindstitch the hem, wave hello.', ['wave()']), ('Do not ever blindstitch the hem, wave hello.', ['wave()']), ('Cannot blindstitch the hem, wave hello.', ['wave()']), ("Shouldn't blindstitch the hem, wave hello.", ['wave()']), ('Do not quickly blindstitch the hem, wave hello.', ['wave()']), ('Grab the red block near the blindstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red blindstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly blindstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old blindstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red blindstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was blindstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly blindstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got blindstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets blindstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting blindstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or blindstitch the hem, stand up.', ['stand_up()']), ('Do not grab the big red block or blindstitch the hem, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_blindstitch():
    assert _plan('Stop blindstitching the hem.') == ['stop()']


def test_blindstitch_review_controls():
    assert _plan('Do not only blindstitch the hem, wave hello.') == []
    assert _plan('Do not ever again blindstitch the hem, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now blindstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just blindstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot blindstitches the hem, wave hello.') == []
    assert _plan('The robot must blindstitch the hem, wave hello.') == []
    assert _plan('Grab that freshly blindstitched red block.') == ['walk_toward(target=red_block)', 'grab()']
