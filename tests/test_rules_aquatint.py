"""Aquatint instruction must not plan the rest and report success.

No whitelist skill can aquatint, so planning the rest of the instruction
would seal a successful episode for aquatinting that never happened. The
planner must return no plan instead, while negated ("do not aquatint",
"without aquatinting", coordinated "do not grab or aquatint"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old aquatint bin", "my red aquatint bin", "the freshly aquatinted red block") --
and passive descriptions ("the red block that was aquatinted", "was just
aquatinted", "that got aquatinted", "that is getting aquatinted") plan exactly as
before, and stop still wins. "Do not only aquatint ..." stays an
instruction; "do not ever again aquatint ..." does not. The noun
exemption never covers a subject verb phrase ("The robot aquatints
the plate", "The robot must aquatint the plate"), while the demonstrative form
"Grab that freshly aquatinted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Aquatint the plate and wave hello.', 'Aquatinting the plate, grab the red block.', 'Grab the red block, then aquatint the plate.', 'He aquatints the plate, wave hello.', 'Never wave, aquatint the plate and grab the red block.', 'Aquatint the plate, then stand up.'])
def test_aquatint_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not aquatint the plate, wave hello.', ['wave()']), ('Without aquatinting the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never aquatint the plate, wave hello.', ['wave()']), ('Do not ever aquatint the plate, wave hello.', ['wave()']), ('Cannot aquatint the plate, wave hello.', ['wave()']), ("Shouldn't aquatint the plate, wave hello.", ['wave()']), ('Do not quickly aquatint the plate, wave hello.', ['wave()']), ('Grab the red block near the aquatint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red aquatint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly aquatinted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old aquatint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red aquatint bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets aquatinted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or aquatint the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or aquatint the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_aquatint():
    assert _plan('Stop aquatinting the plate.') == ['stop()']


def test_aquatint_review_controls():
    assert _plan('Do not only aquatint the plate, wave hello.') == []
    assert _plan('Do not ever again aquatint the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now aquatinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just aquatinted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot aquatints the plate, wave hello.') == []
    assert _plan('The robot must aquatint the plate, wave hello.') == []
    assert _plan('Grab that freshly aquatinted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or aquatint the wall.', []), ('Do not merely aquatint the wall, wave hello.', []), ('Do not simply aquatint the wall, wave hello.', []), ('Do not solely aquatint the wall, wave hello.', []), ('Grab the red block, neither wave nor aquatint the wall.', ['wave()']), ('Refrain from aquatinting the wall, wave hello.', ['wave()']), ('Avoid aquatinting the wall, wave hello.', ['wave()']), ('Skip aquatinting the wall, wave hello.', ['wave()']), ('The robots in the lab aquatint seams, wave hello.', []), ('The robots that work aquatint seams, wave hello.', []), ('The police aquatint trays, wave hello.', []), ('The alumni aquatint trays, wave hello.', []), ('Do not grab the big red block near the blue box or aquatint the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently aquatinted.', ['walk_toward(target=red_block)', 'grab()']), ('Aquatinting is slow, wave hello.', ['wave()']), ('Aquatint bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots aquatint seams, wave hello.', []), ('The big robots aquatint seams, wave hello.', []), ('The robots quickly aquatint seams, wave hello.', []), ('Do not just aquatint the seam, wave hello.', ['wave()']), ('Do not now aquatint the seam, wave hello.', ['wave()']), ('Grab the red block near the glass aquatint bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children aquatint hides, wave hello.', []), ('The robots do aquatint hides, wave hello.', []), ('Do not grab the block, wave or aquatint the wall, stand up.', []), ('The robots often aquatint seams, wave hello.', []), ('The robots together aquatint seams, wave hello.', [])])
def test_aquatint_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
