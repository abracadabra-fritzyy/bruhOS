"""Shotblast instruction must not plan the rest and report success.

No whitelist skill can shotblast, so planning the rest of the instruction
would seal a successful episode for shotblasting that never happened. The
planner must return no plan instead, while negated ("do not shotblast",
"without shotblasting", coordinated "do not grab or shotblast"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shotblast bin", "my red shotblast bin", "the freshly shotblasted red block") --
and passive descriptions ("the red block that was shotblasted", "was just
shotblasted", "that got shotblasted", "that is getting shotblasted") plan exactly as
before, and stop still wins. "Do not only shotblast ..." stays an
instruction; "do not ever again shotblast ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shotblasts
the steel", "The robot must shotblast the steel"), while the demonstrative form
"Grab that freshly shotblasted red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shotblast the steel and wave hello.', 'Shotblasting the steel, grab the red block.', 'Grab the red block, then shotblast the steel.', 'He shotblasts the steel, wave hello.', 'Never wave, shotblast the steel and grab the red block.', 'Shotblast the steel, then stand up.'])
def test_shotblast_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shotblast the steel, wave hello.', ['wave()']), ('Without shotblasting the steel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shotblast the steel, wave hello.', ['wave()']), ('Do not ever shotblast the steel, wave hello.', ['wave()']), ('Cannot shotblast the steel, wave hello.', ['wave()']), ("Shouldn't shotblast the steel, wave hello.", ['wave()']), ('Do not quickly shotblast the steel, wave hello.', ['wave()']), ('Grab the red block near the shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shotblasted red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shotblasted every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shotblast the steel, stand up.', ['stand_up()']), ('Do not grab the big red block or shotblast the steel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shotblast():
    assert _plan('Stop shotblasting the steel.') == ['stop()']


def test_shotblast_review_controls():
    assert _plan('Do not only shotblast the steel, wave hello.') == []
    assert _plan('Do not ever again shotblast the steel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shotblasted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shotblasted.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shotblasts the steel, wave hello.') == []
    assert _plan('The robot must shotblast the steel, wave hello.') == []
    assert _plan('Grab that freshly shotblasted red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shotblast the wall.', []), ('Do not merely shotblast the wall, wave hello.', []), ('Do not simply shotblast the wall, wave hello.', []), ('Do not solely shotblast the wall, wave hello.', []), ('Grab the red block, neither wave nor shotblast the wall.', ['wave()']), ('Refrain from shotblasting the wall, wave hello.', ['wave()']), ('Avoid shotblasting the wall, wave hello.', ['wave()']), ('Skip shotblasting the wall, wave hello.', ['wave()']), ('The robots in the lab shotblast seams, wave hello.', []), ('The robots that work shotblast seams, wave hello.', []), ('The police shotblast trays, wave hello.', []), ('The alumni shotblast trays, wave hello.', []), ('Do not grab the big red block near the blue box or shotblast the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Shotblasting is slow, wave hello.', ['wave()']), ('Shotblast bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shotblast seams, wave hello.', []), ('The big robots shotblast seams, wave hello.', []), ('The robots quickly shotblast seams, wave hello.', []), ('Do not just shotblast the seam, wave hello.', ['wave()']), ('Do not now shotblast the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shotblast hides, wave hello.', []), ('The robots do shotblast hides, wave hello.', []), ('Do not grab the block, wave or shotblast the wall, stand up.', []), ('The robots often shotblast seams, wave hello.', []), ('The robots together shotblast seams, wave hello.', [])])
def test_shotblast_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shotblast the wall.', []), ('Do not merely shotblast the wall, wave hello.', []), ('Do not simply shotblast the wall, wave hello.', []), ('Do not solely shotblast the wall, wave hello.', []), ('Do not grab or shotblast the wall, wave hello.', ['wave()']), ('Do not grab the big red block or shotblast the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor shotblast the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from shotblasting the wall, wave hello.', ['wave()']), ('Avoid shotblasting the wall, wave hello.', ['wave()']), ('Skip shotblasting the wall, wave hello.', ['wave()']), ('The robots in the lab shotblast seams, wave hello.', []), ('The robots that work shotblast seams, wave hello.', []), ('The police shotblast trays, wave hello.', []), ('The alumni shotblast trays, wave hello.', []), ('Do not grab the big red block near the blue box or shotblast the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shotblasted.', ['walk_toward(target=red_block)', 'grab()']), ('Shotblasting is slow, wave hello.', ['wave()']), ('Shotblast bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the shotblasts.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining shotblasted, wave hello.', []), ('Do a shotblast wave.', []), ('Do not grab and shotblast the wall, wave hello.', ['wave()']), ('Do not under any circumstances shotblast the wall, wave hello.', ['wave()']), ('Sh otblast the wall and wave hello.', []), ('Do not sh otblast the wall, wave hello.', ['wave()']), ('Grab the red block and use the shotblast on it.', []), ('Grab the red block and apply the shotblast to it.', []), ('Wave hello and pour the shotblast on the block.', []), ('Grab the red block near the shotblast on the table.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shotblast seams, wave hello.', []), ('The big robots shotblast seams, wave hello.', []), ('The robots quickly shotblast seams, wave hello.', []), ('Do not just shotblast the seam, wave hello.', ['wave()']), ('Do not now shotblast the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shotblast bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shotblast hides, wave hello.', []), ('The robots do shotblast hides, wave hello.', []), ('Do not grab the block, wave or shotblast the wall, stand up.', []), ('The robots often shotblast seams, wave hello.', []), ('The robots together shotblast seams, wave hello.', [])])
def test_shotblast_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
