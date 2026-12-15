"""Spitbite instruction must not plan the rest and report success.

No whitelist skill can spitbite, so planning the rest of the instruction
would seal a successful episode for spitbiting that never happened. The
planner must return no plan instead, while negated ("do not spitbite",
"without spitbiting", coordinated "do not grab or spitbite"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old spitbite bin", "my red spitbite bin", "the freshly spitbit red block") --
and passive descriptions ("the red block that was spitbit", "was just
spitbit", "that got spitbit", "that is getting spitbit") plan exactly as
before, and stop still wins. "Do not only spitbite ..." stays an
instruction; "do not ever again spitbite ..." does not. The noun
exemption never covers a subject verb phrase ("The robot spitbites
the plate", "The robot must spitbite the plate"), while the demonstrative form
"Grab that freshly spitbit red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Spitbite the plate and wave hello.', 'Spitbiting the plate, grab the red block.', 'Grab the red block, then spitbite the plate.', 'He spitbites the plate, wave hello.', 'Never wave, spitbite the plate and grab the red block.', 'Spitbite the plate, then stand up.'])
def test_spitbite_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not spitbite the plate, wave hello.', ['wave()']), ('Without spitbiting the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never spitbite the plate, wave hello.', ['wave()']), ('Do not ever spitbite the plate, wave hello.', ['wave()']), ('Cannot spitbite the plate, wave hello.', ['wave()']), ("Shouldn't spitbite the plate, wave hello.", ['wave()']), ('Do not quickly spitbite the plate, wave hello.', ['wave()']), ('Grab the red block near the spitbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red spitbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly spitbit red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old spitbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red spitbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets spitbit every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or spitbite the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or spitbite the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_spitbite():
    assert _plan('Stop spitbiting the plate.') == ['stop()']


def test_spitbite_review_controls():
    assert _plan('Do not only spitbite the plate, wave hello.') == []
    assert _plan('Do not ever again spitbite the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now spitbit.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just spitbit.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot spitbites the plate, wave hello.') == []
    assert _plan('The robot must spitbite the plate, wave hello.') == []
    assert _plan('Grab that freshly spitbit red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or spitbite the wall.', []), ('Do not merely spitbite the wall, wave hello.', []), ('Do not simply spitbite the wall, wave hello.', []), ('Do not solely spitbite the wall, wave hello.', []), ('Grab the red block, neither wave nor spitbite the wall.', ['wave()']), ('Refrain from spitbiting the wall, wave hello.', ['wave()']), ('Avoid spitbiting the wall, wave hello.', ['wave()']), ('Skip spitbiting the wall, wave hello.', ['wave()']), ('The robots in the lab spitbite seams, wave hello.', []), ('The robots that work spitbite seams, wave hello.', []), ('The police spitbite trays, wave hello.', []), ('The alumni spitbite trays, wave hello.', []), ('Do not grab the big red block near the blue box or spitbite the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Spitbiting is slow, wave hello.', ['wave()']), ('Spitbite bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots spitbite seams, wave hello.', []), ('The big robots spitbite seams, wave hello.', []), ('The robots quickly spitbite seams, wave hello.', []), ('Do not just spitbite the seam, wave hello.', ['wave()']), ('Do not now spitbite the seam, wave hello.', ['wave()']), ('Grab the red block near the glass spitbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children spitbite hides, wave hello.', []), ('The robots do spitbite hides, wave hello.', []), ('Do not grab the block, wave or spitbite the wall, stand up.', []), ('The robots often spitbite seams, wave hello.', []), ('The robots together spitbite seams, wave hello.', []), ('Grab the red block near the spitbites.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining spitbitten, wave hello.', []), ('Do a spitbite wave.', []), ('Do not grab and spitbite the wall, wave hello.', ['wave()']), ('Do not under any circumstances spitbite the wall, wave hello.', ['wave()']), ('Sp itbite the wall and wave hello.', []), ('Do not sp itbite the wall, wave hello.', ['wave()']), ('Grab the red block and use the spitbite on it.', []), ('Grab the red block and apply the spitbite to it.', []), ('Wave hello and pour the spitbite on the block.', []), ('Grab the red block near the spitbite on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Spitbite is slow, wave hello.', ['wave()']), ('Spitbite coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab spitbite seams, wave hello.', []), ('The robots that work in the big lab spitbite seams, wave hello.', []), ('Grab the red block spitbit yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block spitbitten, wave hello.', []), ('Grab the red block that remains spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems spitbit.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or spitbite the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or spitbite the wall, stand up.', ['stand_up()']), ('No more spitbiting, wave hello.', ['wave()']), ('Instead of spitbiting, wave hello.', ['wave()']), ('Rather than spitbite the wall, wave hello.', ['wave()']), ('Instead of waving, spitbite the wall.', []), ('Spitbite-free boards are red, wave hello.', ['wave()']), ('Spitbiting the board is slow, wave hello.', ['wave()']), ('Spitbiting seams takes time, wave hello.', ['wave()']), ('Spitbiting the board, grab the red block.', []), ('Spi-tbite the wall and wave hello.', [])])
def test_spitbite_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
