"""Riftsaw instruction must not plan the rest and report success.

No whitelist skill can riftsaw, so planning the rest of the instruction
would seal a successful episode for riftsawing that never happened. The
planner must return no plan instead, while negated ("do not riftsaw",
"without riftsawing", coordinated "do not grab or riftsaw"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old riftsaw bin", "my red riftsaw bin", "the freshly riftsawed red block") --
and passive descriptions ("the red block that was riftsawed", "was just
riftsawed", "that got riftsawed", "that is getting riftsawed") plan exactly as
before, and stop still wins. "Do not only riftsaw ..." stays an
instruction; "do not ever again riftsaw ..." does not. The noun
exemption never covers a subject verb phrase ("The robot riftsaws
the log", "The robot must riftsaw the log"), while the demonstrative form
"Grab that freshly riftsawed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Riftsaw the log and wave hello.', 'Riftsawing the log, grab the red block.', 'Grab the red block, then riftsaw the log.', 'He riftsaws the log, wave hello.', 'Never wave, riftsaw the log and grab the red block.', 'Riftsaw the log, then stand up.'])
def test_riftsaw_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not riftsaw the log, wave hello.', ['wave()']), ('Without riftsawing the log, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never riftsaw the log, wave hello.', ['wave()']), ('Do not ever riftsaw the log, wave hello.', ['wave()']), ('Cannot riftsaw the log, wave hello.', ['wave()']), ("Shouldn't riftsaw the log, wave hello.", ['wave()']), ('Do not quickly riftsaw the log, wave hello.', ['wave()']), ('Grab the red block near the riftsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red riftsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly riftsawed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old riftsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red riftsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets riftsawed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or riftsaw the log, stand up.', ['stand_up()']), ('Do not grab the big red block or riftsaw the log, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_riftsaw():
    assert _plan('Stop riftsawing the log.') == ['stop()']


def test_riftsaw_review_controls():
    assert _plan('Do not only riftsaw the log, wave hello.') == []
    assert _plan('Do not ever again riftsaw the log, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now riftsawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just riftsawed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot riftsaws the log, wave hello.') == []
    assert _plan('The robot must riftsaw the log, wave hello.') == []
    assert _plan('Grab that freshly riftsawed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or riftsaw the wall.', []), ('Do not merely riftsaw the wall, wave hello.', []), ('Do not simply riftsaw the wall, wave hello.', []), ('Do not solely riftsaw the wall, wave hello.', []), ('Grab the red block, neither wave nor riftsaw the wall.', ['wave()']), ('Refrain from riftsawing the wall, wave hello.', ['wave()']), ('Avoid riftsawing the wall, wave hello.', ['wave()']), ('Skip riftsawing the wall, wave hello.', ['wave()']), ('The robots in the lab riftsaw seams, wave hello.', []), ('The robots that work riftsaw seams, wave hello.', []), ('The police riftsaw trays, wave hello.', []), ('The alumni riftsaw trays, wave hello.', []), ('Do not grab the big red block near the blue box or riftsaw the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently riftsawed.', ['walk_toward(target=red_block)', 'grab()']), ('Riftsawing is slow, wave hello.', ['wave()']), ('Riftsaw bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots riftsaw seams, wave hello.', []), ('The big robots riftsaw seams, wave hello.', []), ('The robots quickly riftsaw seams, wave hello.', []), ('Do not just riftsaw the seam, wave hello.', ['wave()']), ('Do not now riftsaw the seam, wave hello.', ['wave()']), ('Grab the red block near the glass riftsaw bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children riftsaw hides, wave hello.', []), ('The robots do riftsaw hides, wave hello.', []), ('Do not grab the block, wave or riftsaw the wall, stand up.', []), ('The robots often riftsaw seams, wave hello.', []), ('The robots together riftsaw seams, wave hello.', [])])
def test_riftsaw_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
