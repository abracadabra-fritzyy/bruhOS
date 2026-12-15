"""Monotype instruction must not plan the rest and report success.

No whitelist skill can monotype, so planning the rest of the instruction
would seal a successful episode for monotyping that never happened. The
planner must return no plan instead, while negated ("do not monotype",
"without monotyping", coordinated "do not grab or monotype"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old monotype bin", "my red monotype bin", "the freshly monotyped red block") --
and passive descriptions ("the red block that was monotyped", "was just
monotyped", "that got monotyped", "that is getting monotyped") plan exactly as
before, and stop still wins. "Do not only monotype ..." stays an
instruction; "do not ever again monotype ..." does not. The noun
exemption never covers a subject verb phrase ("The robot monotypes
the plate", "The robot must monotype the plate"), while the demonstrative form
"Grab that freshly monotyped red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Monotype the plate and wave hello.', 'Monotyping the plate, grab the red block.', 'Grab the red block, then monotype the plate.', 'He monotypes the plate, wave hello.', 'Never wave, monotype the plate and grab the red block.', 'Monotype the plate, then stand up.'])
def test_monotype_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not monotype the plate, wave hello.', ['wave()']), ('Without monotyping the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never monotype the plate, wave hello.', ['wave()']), ('Do not ever monotype the plate, wave hello.', ['wave()']), ('Cannot monotype the plate, wave hello.', ['wave()']), ("Shouldn't monotype the plate, wave hello.", ['wave()']), ('Do not quickly monotype the plate, wave hello.', ['wave()']), ('Grab the red block near the monotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red monotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly monotyped red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old monotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red monotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets monotyped every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or monotype the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or monotype the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_monotype():
    assert _plan('Stop monotyping the plate.') == ['stop()']


def test_monotype_review_controls():
    assert _plan('Do not only monotype the plate, wave hello.') == []
    assert _plan('Do not ever again monotype the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now monotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just monotyped.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot monotypes the plate, wave hello.') == []
    assert _plan('The robot must monotype the plate, wave hello.') == []
    assert _plan('Grab that freshly monotyped red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or monotype the wall.', []), ('Do not merely monotype the wall, wave hello.', []), ('Do not simply monotype the wall, wave hello.', []), ('Do not solely monotype the wall, wave hello.', []), ('Grab the red block, neither wave nor monotype the wall.', ['wave()']), ('Refrain from monotyping the wall, wave hello.', ['wave()']), ('Avoid monotyping the wall, wave hello.', ['wave()']), ('Skip monotyping the wall, wave hello.', ['wave()']), ('The robots in the lab monotype seams, wave hello.', []), ('The robots that work monotype seams, wave hello.', []), ('The police monotype trays, wave hello.', []), ('The alumni monotype trays, wave hello.', []), ('Do not grab the big red block near the blue box or monotype the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently monotyped.', ['walk_toward(target=red_block)', 'grab()']), ('Monotyping is slow, wave hello.', ['wave()']), ('Monotype bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots monotype seams, wave hello.', []), ('The big robots monotype seams, wave hello.', []), ('The robots quickly monotype seams, wave hello.', []), ('Do not just monotype the seam, wave hello.', ['wave()']), ('Do not now monotype the seam, wave hello.', ['wave()']), ('Grab the red block near the glass monotype bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children monotype hides, wave hello.', []), ('The robots do monotype hides, wave hello.', []), ('Do not grab the block, wave or monotype the wall, stand up.', []), ('The robots often monotype seams, wave hello.', []), ('The robots together monotype seams, wave hello.', [])])
def test_monotype_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
