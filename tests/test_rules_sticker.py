"""Sticker instruction must not plan the rest and report success.

No whitelist skill can sticker, so planning the rest of the instruction
would seal a successful episode for stickering that never happened. The
planner must return no plan instead, while negated ("do not sticker",
"without stickering", coordinated "do not grab or sticker"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old sticker bin", "my red sticker bin", "the freshly stickered red block") --
and passive descriptions ("the red block that was stickered", "was just
stickered", "that got stickered", "that is getting stickered") plan exactly as
before, and stop still wins. "Do not only sticker ..." stays an
instruction; "do not ever again sticker ..." does not. The noun
exemption never covers a subject verb phrase ("The robot stickers
the lumber", "The robot must sticker the lumber"), while the demonstrative form
"Grab that freshly stickered red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Sticker the lumber and wave hello.', 'Stickering the lumber, grab the red block.', 'Grab the red block, then sticker the lumber.', 'He stickers the lumber, wave hello.', 'Never wave, sticker the lumber and grab the red block.', 'Sticker the lumber, then stand up.'])
def test_sticker_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not sticker the lumber, wave hello.', ['wave()']), ('Without stickering the lumber, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never sticker the lumber, wave hello.', ['wave()']), ('Do not ever sticker the lumber, wave hello.', ['wave()']), ('Cannot sticker the lumber, wave hello.', ['wave()']), ("Shouldn't sticker the lumber, wave hello.", ['wave()']), ('Do not quickly sticker the lumber, wave hello.', ['wave()']), ('Grab the red block near the sticker bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red sticker bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly stickered red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old sticker bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red sticker bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was stickered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly stickered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got stickered.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets stickered every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting stickered.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or sticker the lumber, stand up.', ['stand_up()']), ('Do not grab the big red block or sticker the lumber, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_sticker():
    assert _plan('Stop stickering the lumber.') == ['stop()']


def test_sticker_review_controls():
    assert _plan('Do not only sticker the lumber, wave hello.') == []
    assert _plan('Do not ever again sticker the lumber, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now stickered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just stickered.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot stickers the lumber, wave hello.') == []
    assert _plan('The robot must sticker the lumber, wave hello.') == []
    assert _plan('Grab that freshly stickered red block.') == ['walk_toward(target=red_block)', 'grab()']
