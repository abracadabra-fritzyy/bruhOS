"""Moire instruction must not plan the rest and report success.

No whitelist skill can moire, so planning the rest of the instruction
would seal a successful episode for moiring that never happened. The
planner must return no plan instead, while negated ("do not moire",
"without moiring", coordinated "do not grab or moire"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old moire bin", "my red moire bin", "the freshly moired red block") --
and passive descriptions ("the red block that was moired", "was just
moired", "that got moired", "that is getting moired") plan exactly as
before, and stop still wins. "Do not only moire ..." stays an
instruction; "do not ever again moire ..." does not. The noun
exemption never covers a subject verb phrase ("The robot moires
the cloth", "The robot must moire the cloth"), while the demonstrative form
"Grab that freshly moired red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Moire the cloth and wave hello.', 'Moiring the cloth, grab the red block.', 'Grab the red block, then moire the cloth.', 'He moires the cloth, wave hello.', 'Never wave, moire the cloth and grab the red block.', 'Moire the cloth, then stand up.'])
def test_moire_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not moire the cloth, wave hello.', ['wave()']), ('Without moiring the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never moire the cloth, wave hello.', ['wave()']), ('Do not ever moire the cloth, wave hello.', ['wave()']), ('Cannot moire the cloth, wave hello.', ['wave()']), ("Shouldn't moire the cloth, wave hello.", ['wave()']), ('Do not quickly moire the cloth, wave hello.', ['wave()']), ('Grab the red block near the moire bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red moire bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly moired red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old moire bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red moire bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was moired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly moired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got moired.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets moired every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting moired.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or moire the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or moire the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_moire():
    assert _plan('Stop moiring the cloth.') == ['stop()']


def test_moire_review_controls():
    assert _plan('Do not only moire the cloth, wave hello.') == []
    assert _plan('Do not ever again moire the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now moired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just moired.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot moires the cloth, wave hello.') == []
    assert _plan('The robot must moire the cloth, wave hello.') == []
    assert _plan('Grab that freshly moired red block.') == ['walk_toward(target=red_block)', 'grab()']
