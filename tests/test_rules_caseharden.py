"""Caseharden instruction must not plan the rest and report success.

No whitelist skill can caseharden, so planning the rest of the instruction
would seal a successful episode for casehardening that never happened. The
planner must return no plan instead, while negated ("do not caseharden",
"without casehardening", coordinated "do not grab or caseharden"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old caseharden bin", "my red caseharden bin", "the freshly casehardened red block") --
and passive descriptions ("the red block that was casehardened", "was just
casehardened", "that got casehardened", "that is getting casehardened") plan exactly as
before, and stop still wins. "Do not only caseharden ..." stays an
instruction; "do not ever again caseharden ..." does not. The noun
exemption never covers a subject verb phrase ("The robot casehardens
the steel", "The robot must caseharden the steel"), while the demonstrative form
"Grab that freshly casehardened red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Caseharden the steel and wave hello.', 'Casehardening the steel, grab the red block.', 'Grab the red block, then caseharden the steel.', 'He casehardens the steel, wave hello.', 'Never wave, caseharden the steel and grab the red block.', 'Caseharden the steel, then stand up.'])
def test_caseharden_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not caseharden the steel, wave hello.', ['wave()']), ('Without casehardening the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never caseharden the steel, wave hello.', ['wave()']), ('Do not ever caseharden the steel, wave hello.', ['wave()']), ('Cannot caseharden the steel, wave hello.', ['wave()']), ("Shouldn't caseharden the steel, wave hello.", ['wave()']), ('Do not quickly caseharden the steel, wave hello.', ['wave()']), ('Grab the red block near the caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly casehardened red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets casehardened every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or caseharden the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or caseharden the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_caseharden():
    assert _plan('Stop casehardening the steel.') == ['stop()']


def test_caseharden_review_controls():
    assert _plan('Do not only caseharden the steel, wave hello.') == []
    assert _plan('Do not ever again caseharden the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now casehardened.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just casehardened.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot casehardens the steel, wave hello.') == []
    assert _plan('The robot must caseharden the steel, wave hello.') == []
    assert _plan('Grab that freshly casehardened red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or caseharden the wall.', []), ('Do not merely caseharden the wall, wave hello.', []), ('Do not simply caseharden the wall, wave hello.', []), ('Do not solely caseharden the wall, wave hello.', []), ('Grab the red block, neither wave nor caseharden the wall.', ['wave()']), ('Refrain from casehardening the wall, wave hello.', ['wave()']), ('Avoid casehardening the wall, wave hello.', ['wave()']), ('Skip casehardening the wall, wave hello.', ['wave()']), ('The robots in the lab caseharden seams, wave hello.', []), ('The robots that work caseharden seams, wave hello.', []), ('The police caseharden trays, wave hello.', []), ('The alumni caseharden trays, wave hello.', []), ('Do not grab the big red block near the blue box or caseharden the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Casehardening is slow, wave hello.', ['wave()']), ('Caseharden bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots caseharden seams, wave hello.', []), ('The big robots caseharden seams, wave hello.', []), ('The robots quickly caseharden seams, wave hello.', []), ('Do not just caseharden the seam, wave hello.', ['wave()']), ('Do not now caseharden the seam, wave hello.', ['wave()']), ('Grab the red block near the glass caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children caseharden hides, wave hello.', []), ('The robots do caseharden hides, wave hello.', []), ('Do not grab the block, wave or caseharden the wall, stand up.', []), ('The robots often caseharden seams, wave hello.', []), ('The robots together caseharden seams, wave hello.', [])])
def test_caseharden_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or caseharden the wall.', []), ('Do not merely caseharden the wall, wave hello.', []), ('Do not simply caseharden the wall, wave hello.', []), ('Do not solely caseharden the wall, wave hello.', []), ('Do not grab or caseharden the wall, wave hello.', ['wave()']), ('Do not grab the big red block or caseharden the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor caseharden the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from casehardening the wall, wave hello.', ['wave()']), ('Avoid casehardening the wall, wave hello.', ['wave()']), ('Skip casehardening the wall, wave hello.', ['wave()']), ('The robots in the lab caseharden seams, wave hello.', []), ('The robots that work caseharden seams, wave hello.', []), ('The police caseharden trays, wave hello.', []), ('The alumni caseharden trays, wave hello.', []), ('Do not grab the big red block near the blue box or caseharden the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently casehardened.', ['walk_toward(target=red_block)', 'grab()']), ('Casehardening is slow, wave hello.', ['wave()']), ('Caseharden bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the casehardens.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining casehardened, wave hello.', []), ('Do a caseharden wave.', []), ('Do not grab and caseharden the wall, wave hello.', ['wave()']), ('Do not under any circumstances caseharden the wall, wave hello.', ['wave()']), ('Ca seharden the wall and wave hello.', []), ('Do not ca seharden the wall, wave hello.', ['wave()']), ('Grab the red block and use the caseharden on it.', []), ('Grab the red block and apply the caseharden to it.', []), ('Wave hello and pour the caseharden on the block.', []), ('Grab the red block near the caseharden on the table.', ['walk_toward(target=red_block)', 'grab()']), ('The robots caseharden seams, wave hello.', []), ('The big robots caseharden seams, wave hello.', []), ('The robots quickly caseharden seams, wave hello.', []), ('Do not just caseharden the seam, wave hello.', ['wave()']), ('Do not now caseharden the seam, wave hello.', ['wave()']), ('Grab the red block near the glass caseharden bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children caseharden hides, wave hello.', []), ('The robots do caseharden hides, wave hello.', []), ('Do not grab the block, wave or caseharden the wall, stand up.', []), ('The robots often caseharden seams, wave hello.', []), ('The robots together caseharden seams, wave hello.', [])])
def test_caseharden_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
