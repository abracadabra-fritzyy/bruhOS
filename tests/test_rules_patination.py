"""Patination instruction must not plan the rest and report success.

No whitelist skill can patination, so planning the rest of the instruction
would seal a successful episode for patinationing that never happened. The
planner must return no plan instead, while negated ("do not patination",
"without patinationing", coordinated "do not grab or patination"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old patination bin", "my red patination bin", "the freshly patinationed red block") --
and passive descriptions ("the red block that was patinationed", "was just
patinationed", "that got patinationed", "that is getting patinationed") plan exactly as
before, and stop still wins. "Do not only patination ..." stays an
instruction; "do not ever again patination ..." does not. The noun
exemption never covers a subject verb phrase ("The robot patinations
the bronze", "The robot must patination the bronze"), while the demonstrative form
"Grab that freshly patinationed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Patination the bronze and wave hello.', 'Patinationing the bronze, grab the red block.', 'Grab the red block, then patination the bronze.', 'He patinations the bronze, wave hello.', 'Never wave, patination the bronze and grab the red block.', 'Patination the bronze, then stand up.'])
def test_patination_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not patination the bronze, wave hello.', ['wave()']), ('Without patinationing the bronze, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never patination the bronze, wave hello.', ['wave()']), ('Do not ever patination the bronze, wave hello.', ['wave()']), ('Cannot patination the bronze, wave hello.', ['wave()']), ("Shouldn't patination the bronze, wave hello.", ['wave()']), ('Do not quickly patination the bronze, wave hello.', ['wave()']), ('Grab the red block near the patination bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red patination bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly patinationed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old patination bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red patination bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets patinationed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or patination the bronze, stand up.', ['stand_up()']), ('Do not grab the big red block or patination the bronze, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_patination():
    assert _plan('Stop patinationing the bronze.') == ['stop()']


def test_patination_review_controls():
    assert _plan('Do not only patination the bronze, wave hello.') == []
    assert _plan('Do not ever again patination the bronze, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now patinationed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just patinationed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot patinations the bronze, wave hello.') == []
    assert _plan('The robot must patination the bronze, wave hello.') == []
    assert _plan('Grab that freshly patinationed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or patination the wall.', []), ('Do not merely patination the wall, wave hello.', []), ('Do not simply patination the wall, wave hello.', []), ('Do not solely patination the wall, wave hello.', []), ('Grab the red block, neither wave nor patination the wall.', ['wave()']), ('Refrain from patinationing the wall, wave hello.', ['wave()']), ('Avoid patinationing the wall, wave hello.', ['wave()']), ('Skip patinationing the wall, wave hello.', ['wave()']), ('The robots in the lab patination seams, wave hello.', []), ('The robots that work patination seams, wave hello.', []), ('The police patination trays, wave hello.', []), ('The alumni patination trays, wave hello.', []), ('Do not grab the big red block near the blue box or patination the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Patinationing is slow, wave hello.', ['wave()']), ('Patination bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots patination seams, wave hello.', []), ('The big robots patination seams, wave hello.', []), ('The robots quickly patination seams, wave hello.', []), ('Do not just patination the seam, wave hello.', ['wave()']), ('Do not now patination the seam, wave hello.', ['wave()']), ('Grab the red block near the glass patination bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children patination hides, wave hello.', []), ('The robots do patination hides, wave hello.', []), ('Do not grab the block, wave or patination the wall, stand up.', []), ('The robots often patination seams, wave hello.', []), ('The robots together patination seams, wave hello.', []), ('Grab the red block near the patinations.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining patinationed, wave hello.', []), ('Do a patination wave.', []), ('Do not grab and patination the wall, wave hello.', ['wave()']), ('Do not under any circumstances patination the wall, wave hello.', ['wave()']), ('Pa tination the wall and wave hello.', []), ('Do not pa tination the wall, wave hello.', ['wave()']), ('Grab the red block and use the patination on it.', []), ('Grab the red block and apply the patination to it.', []), ('Wave hello and pour the patination on the block.', []), ('Grab the red block near the patination on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Patination is slow, wave hello.', ['wave()']), ('Patination coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab patination seams, wave hello.', []), ('The robots that work in the big lab patination seams, wave hello.', []), ('Grab the red block patinationed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block patinationed, wave hello.', []), ('Grab the red block that remains patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems patinationed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or patination the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or patination the wall, stand up.', ['stand_up()']), ('No more patinationing, wave hello.', ['wave()']), ('Instead of patinationing, wave hello.', ['wave()']), ('Rather than patination the wall, wave hello.', ['wave()']), ('Instead of waving, patination the wall.', []), ('Patination-free boards are red, wave hello.', ['wave()']), ('Patinationing the board is slow, wave hello.', ['wave()']), ('Patinationing seams takes time, wave hello.', ['wave()']), ('Patinationing the board, grab the red block.', []), ('Pat-ination the wall and wave hello.', []), ('Do a patination.', []), ('Make a patination.', []), ('Perform a patination.', []), ('Give it a patination.', []), ('Do a patination on the seam, wave hello.', []), ('Do a quick patination, wave hello.', []), ('Do not do a patination, wave hello.', ['wave()']), ('Never give it a patination, wave hello.', ['wave()']), ('Grab the patination bin.', ['walk_toward(target=box)', 'grab()']), ('Make a patination bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot patination pots, wave hello.', []), ('The robot patination cloth, wave hello.', []), ('The big robot patination pots, wave hello.', []), ('It patination pots, wave hello.', []), ('The red patination pots are red, wave hello.', ['wave()']), ('The patination pots are red, wave hello.', ['wave()']), ('The robot patination bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or patination the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or patination the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or patination the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or patination the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, patination the wall.', [])])
def test_patination_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
