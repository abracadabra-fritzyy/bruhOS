"""Foulbite instruction must not plan the rest and report success.

No whitelist skill can foulbite, so planning the rest of the instruction
would seal a successful episode for foulbiting that never happened. The
planner must return no plan instead, while negated ("do not foulbite",
"without foulbiting", coordinated "do not grab or foulbite"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old foulbite bin", "my red foulbite bin", "the freshly foulbited red block") --
and passive descriptions ("the red block that was foulbited", "was just
foulbited", "that got foulbited", "that is getting foulbited") plan exactly as
before, and stop still wins. "Do not only foulbite ..." stays an
instruction; "do not ever again foulbite ..." does not. The noun
exemption never covers a subject verb phrase ("The robot foulbites
the plate", "The robot must foulbite the plate"), while the demonstrative form
"Grab that freshly foulbited red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Foulbite the plate and wave hello.', 'Foulbiting the plate, grab the red block.', 'Grab the red block, then foulbite the plate.', 'He foulbites the plate, wave hello.', 'Never wave, foulbite the plate and grab the red block.', 'Foulbite the plate, then stand up.'])
def test_foulbite_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not foulbite the plate, wave hello.', ['wave()']), ('Without foulbiting the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never foulbite the plate, wave hello.', ['wave()']), ('Do not ever foulbite the plate, wave hello.', ['wave()']), ('Cannot foulbite the plate, wave hello.', ['wave()']), ("Shouldn't foulbite the plate, wave hello.", ['wave()']), ('Do not quickly foulbite the plate, wave hello.', ['wave()']), ('Grab the red block near the foulbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red foulbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly foulbited red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old foulbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red foulbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets foulbited every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or foulbite the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or foulbite the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_foulbite():
    assert _plan('Stop foulbiting the plate.') == ['stop()']


def test_foulbite_review_controls():
    assert _plan('Do not only foulbite the plate, wave hello.') == []
    assert _plan('Do not ever again foulbite the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now foulbited.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just foulbited.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot foulbites the plate, wave hello.') == []
    assert _plan('The robot must foulbite the plate, wave hello.') == []
    assert _plan('Grab that freshly foulbited red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or foulbite the wall.', []), ('Do not merely foulbite the wall, wave hello.', []), ('Do not simply foulbite the wall, wave hello.', []), ('Do not solely foulbite the wall, wave hello.', []), ('Grab the red block, neither wave nor foulbite the wall.', ['wave()']), ('Refrain from foulbiting the wall, wave hello.', ['wave()']), ('Avoid foulbiting the wall, wave hello.', ['wave()']), ('Skip foulbiting the wall, wave hello.', ['wave()']), ('The robots in the lab foulbite seams, wave hello.', []), ('The robots that work foulbite seams, wave hello.', []), ('The police foulbite trays, wave hello.', []), ('The alumni foulbite trays, wave hello.', []), ('Do not grab the big red block near the blue box or foulbite the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Foulbiting is slow, wave hello.', ['wave()']), ('Foulbite bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots foulbite seams, wave hello.', []), ('The big robots foulbite seams, wave hello.', []), ('The robots quickly foulbite seams, wave hello.', []), ('Do not just foulbite the seam, wave hello.', ['wave()']), ('Do not now foulbite the seam, wave hello.', ['wave()']), ('Grab the red block near the glass foulbite bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children foulbite hides, wave hello.', []), ('The robots do foulbite hides, wave hello.', []), ('Do not grab the block, wave or foulbite the wall, stand up.', []), ('The robots often foulbite seams, wave hello.', []), ('The robots together foulbite seams, wave hello.', []), ('Grab the red block near the foulbites.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining foulbited, wave hello.', []), ('Do a foulbite wave.', []), ('Do not grab and foulbite the wall, wave hello.', ['wave()']), ('Do not under any circumstances foulbite the wall, wave hello.', ['wave()']), ('Fo ulbite the wall and wave hello.', []), ('Do not fo ulbite the wall, wave hello.', ['wave()']), ('Grab the red block and use the foulbite on it.', []), ('Grab the red block and apply the foulbite to it.', []), ('Wave hello and pour the foulbite on the block.', []), ('Grab the red block near the foulbite on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Foulbite is slow, wave hello.', ['wave()']), ('Foulbite coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab foulbite seams, wave hello.', []), ('The robots that work in the big lab foulbite seams, wave hello.', []), ('Grab the red block foulbited yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block foulbited, wave hello.', []), ('Grab the red block that remains foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems foulbited.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or foulbite the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or foulbite the wall, stand up.', ['stand_up()']), ('No more foulbiting, wave hello.', ['wave()']), ('Instead of foulbiting, wave hello.', ['wave()']), ('Rather than foulbite the wall, wave hello.', ['wave()']), ('Instead of waving, foulbite the wall.', []), ('Foulbite-free boards are red, wave hello.', ['wave()']), ('Foulbiting the board is slow, wave hello.', ['wave()']), ('Foulbiting seams takes time, wave hello.', ['wave()']), ('Foulbiting the board, grab the red block.', []), ('Fou-lbite the wall and wave hello.', []), ('Do a foulbite.', []), ('Make a foulbite.', []), ('Perform a foulbite.', []), ('Give it a foulbite.', []), ('Do a foulbite on the seam, wave hello.', []), ('Do a quick foulbite, wave hello.', []), ('Do not do a foulbite, wave hello.', ['wave()']), ('Never give it a foulbite, wave hello.', ['wave()']), ('Grab the foulbite bin.', ['walk_toward(target=box)', 'grab()']), ('Make a foulbite bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot foulbite pots, wave hello.', []), ('The robot foulbite cloth, wave hello.', []), ('The big robot foulbite pots, wave hello.', []), ('It foulbite pots, wave hello.', []), ('The red foulbite pots are red, wave hello.', ['wave()']), ('The foulbite pots are red, wave hello.', ['wave()']), ('The robot foulbite bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or foulbite the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or foulbite the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or foulbite the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or foulbite the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, foulbite the wall.', [])])
def test_foulbite_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
