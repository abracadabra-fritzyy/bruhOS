"""Lithograph instruction must not plan the rest and report success.

No whitelist skill can lithograph, so planning the rest of the instruction
would seal a successful episode for lithographing that never happened. The
planner must return no plan instead, while negated ("do not lithograph",
"without lithographing", coordinated "do not grab or lithograph"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lithograph bin", "my red lithograph bin", "the freshly lithographed red block") --
and passive descriptions ("the red block that was lithographed", "was just
lithographed", "that got lithographed", "that is getting lithographed") plan exactly as
before, and stop still wins. "Do not only lithograph ..." stays an
instruction; "do not ever again lithograph ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lithographs
the stone", "The robot must lithograph the stone"), while the demonstrative form
"Grab that freshly lithographed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lithograph the stone and wave hello.', 'Lithographing the stone, grab the red block.', 'Grab the red block, then lithograph the stone.', 'He lithographs the stone, wave hello.', 'Never wave, lithograph the stone and grab the red block.', 'Lithograph the stone, then stand up.'])
def test_lithograph_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lithograph the stone, wave hello.', ['wave()']), ('Without lithographing the stone, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lithograph the stone, wave hello.', ['wave()']), ('Do not ever lithograph the stone, wave hello.', ['wave()']), ('Cannot lithograph the stone, wave hello.', ['wave()']), ("Shouldn't lithograph the stone, wave hello.", ['wave()']), ('Do not quickly lithograph the stone, wave hello.', ['wave()']), ('Grab the red block near the lithograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lithograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lithographed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lithograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lithograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lithographed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lithograph the stone, stand up.', ['stand_up()']), ('Do not grab the big red block or lithograph the stone, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lithograph():
    assert _plan('Stop lithographing the stone.') == ['stop()']


def test_lithograph_review_controls():
    assert _plan('Do not only lithograph the stone, wave hello.') == []
    assert _plan('Do not ever again lithograph the stone, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lithographed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lithographed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lithographs the stone, wave hello.') == []
    assert _plan('The robot must lithograph the stone, wave hello.') == []
    assert _plan('Grab that freshly lithographed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lithograph the wall.', []), ('Do not merely lithograph the wall, wave hello.', []), ('Do not simply lithograph the wall, wave hello.', []), ('Do not solely lithograph the wall, wave hello.', []), ('Grab the red block, neither wave nor lithograph the wall.', ['wave()']), ('Refrain from lithographing the wall, wave hello.', ['wave()']), ('Avoid lithographing the wall, wave hello.', ['wave()']), ('Skip lithographing the wall, wave hello.', ['wave()']), ('The robots in the lab lithograph seams, wave hello.', []), ('The robots that work lithograph seams, wave hello.', []), ('The police lithograph trays, wave hello.', []), ('The alumni lithograph trays, wave hello.', []), ('Do not grab the big red block near the blue box or lithograph the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently lithographed.', ['walk_toward(target=red_block)', 'grab()']), ('Lithographing is slow, wave hello.', ['wave()']), ('Lithograph bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lithograph seams, wave hello.', []), ('The big robots lithograph seams, wave hello.', []), ('The robots quickly lithograph seams, wave hello.', []), ('Do not just lithograph the seam, wave hello.', ['wave()']), ('Do not now lithograph the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lithograph bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lithograph hides, wave hello.', []), ('The robots do lithograph hides, wave hello.', []), ('Do not grab the block, wave or lithograph the wall, stand up.', []), ('The robots often lithograph seams, wave hello.', []), ('The robots together lithograph seams, wave hello.', [])])
def test_lithograph_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
