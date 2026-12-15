"""Letterpress instruction must not plan the rest and report success.

No whitelist skill can letterpress, so planning the rest of the instruction
would seal a successful episode for letterpressing that never happened. The
planner must return no plan instead, while negated ("do not letterpress",
"without letterpressing", coordinated "do not grab or letterpress"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old letterpress bin", "my red letterpress bin", "the freshly letterpressed red block") --
and passive descriptions ("the red block that was letterpressed", "was just
letterpressed", "that got letterpressed", "that is getting letterpressed") plan exactly as
before, and stop still wins. "Do not only letterpress ..." stays an
instruction; "do not ever again letterpress ..." does not. The noun
exemption never covers a subject verb phrase ("The robot letterpresses
the sheet", "The robot must letterpress the sheet"), while the demonstrative form
"Grab that freshly letterpressed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Letterpress the sheet and wave hello.', 'Letterpressing the sheet, grab the red block.', 'Grab the red block, then letterpress the sheet.', 'He letterpresses the sheet, wave hello.', 'Never wave, letterpress the sheet and grab the red block.', 'Letterpress the sheet, then stand up.'])
def test_letterpress_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not letterpress the sheet, wave hello.', ['wave()']), ('Without letterpressing the sheet, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never letterpress the sheet, wave hello.', ['wave()']), ('Do not ever letterpress the sheet, wave hello.', ['wave()']), ('Cannot letterpress the sheet, wave hello.', ['wave()']), ("Shouldn't letterpress the sheet, wave hello.", ['wave()']), ('Do not quickly letterpress the sheet, wave hello.', ['wave()']), ('Grab the red block near the letterpress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red letterpress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly letterpressed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old letterpress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red letterpress bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was letterpressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly letterpressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got letterpressed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets letterpressed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting letterpressed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or letterpress the sheet, stand up.', ['stand_up()']), ('Do not grab the big red block or letterpress the sheet, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_letterpress():
    assert _plan('Stop letterpressing the sheet.') == ['stop()']


def test_letterpress_review_controls():
    assert _plan('Do not only letterpress the sheet, wave hello.') == []
    assert _plan('Do not ever again letterpress the sheet, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now letterpressed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just letterpressed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot letterpresses the sheet, wave hello.') == []
    assert _plan('The robot must letterpress the sheet, wave hello.') == []
    assert _plan('Grab that freshly letterpressed red block.') == ['walk_toward(target=red_block)', 'grab()']
