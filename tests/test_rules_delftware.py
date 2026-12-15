"""Delftware instruction must not plan the rest and report success.

No whitelist skill can delftware, so planning the rest of the instruction
would seal a successful episode for delftwareing that never happened. The
planner must return no plan instead, while negated ("do not delftware",
"without delftwareing", coordinated "do not grab or delftware"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old delftware bin", "my red delftware bin", "the freshly delftwareed red block") --
and passive descriptions ("the red block that was delftwareed", "was just
delftwareed", "that got delftwareed", "that is getting delftwareed") plan exactly as
before, and stop still wins. "Do not only delftware ..." stays an
instruction; "do not ever again delftware ..." does not. The noun
exemption never covers a subject verb phrase ("The robot delftwares
the plate", "The robot must delftware the plate"), while the demonstrative form
"Grab that freshly delftwareed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Delftware the plate and wave hello.', 'Delftwareing the plate, grab the red block.', 'Grab the red block, then delftware the plate.', 'He delftwares the plate, wave hello.', 'Never wave, delftware the plate and grab the red block.', 'Delftware the plate, then stand up.'])
def test_delftware_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not delftware the plate, wave hello.', ['wave()']), ('Without delftwareing the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never delftware the plate, wave hello.', ['wave()']), ('Do not ever delftware the plate, wave hello.', ['wave()']), ('Cannot delftware the plate, wave hello.', ['wave()']), ("Shouldn't delftware the plate, wave hello.", ['wave()']), ('Do not quickly delftware the plate, wave hello.', ['wave()']), ('Grab the red block near the delftware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red delftware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly delftwareed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old delftware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red delftware bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets delftwareed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or delftware the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or delftware the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_delftware():
    assert _plan('Stop delftwareing the plate.') == ['stop()']


def test_delftware_review_controls():
    assert _plan('Do not only delftware the plate, wave hello.') == []
    assert _plan('Do not ever again delftware the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now delftwareed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just delftwareed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot delftwares the plate, wave hello.') == []
    assert _plan('The robot must delftware the plate, wave hello.') == []
    assert _plan('Grab that freshly delftwareed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or delftware the wall.', []), ('Do not merely delftware the wall, wave hello.', []), ('Do not simply delftware the wall, wave hello.', []), ('Do not solely delftware the wall, wave hello.', []), ('Grab the red block, neither wave nor delftware the wall.', ['wave()']), ('Refrain from delftwareing the wall, wave hello.', ['wave()']), ('Avoid delftwareing the wall, wave hello.', ['wave()']), ('Skip delftwareing the wall, wave hello.', ['wave()']), ('The robots in the lab delftware seams, wave hello.', []), ('The robots that work delftware seams, wave hello.', []), ('The police delftware trays, wave hello.', []), ('The alumni delftware trays, wave hello.', []), ('Do not grab the big red block near the blue box or delftware the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Delftwareing is slow, wave hello.', ['wave()']), ('Delftware bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots delftware seams, wave hello.', []), ('The big robots delftware seams, wave hello.', []), ('The robots quickly delftware seams, wave hello.', []), ('Do not just delftware the seam, wave hello.', ['wave()']), ('Do not now delftware the seam, wave hello.', ['wave()']), ('Grab the red block near the glass delftware bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children delftware hides, wave hello.', []), ('The robots do delftware hides, wave hello.', []), ('Do not grab the block, wave or delftware the wall, stand up.', []), ('The robots often delftware seams, wave hello.', []), ('The robots together delftware seams, wave hello.', []), ('Grab the red block near the delftwares.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining delftwareed, wave hello.', []), ('Do a delftware wave.', []), ('Do not grab and delftware the wall, wave hello.', ['wave()']), ('Do not under any circumstances delftware the wall, wave hello.', ['wave()']), ('De lftware the wall and wave hello.', []), ('Do not de lftware the wall, wave hello.', ['wave()']), ('Grab the red block and use the delftware on it.', []), ('Grab the red block and apply the delftware to it.', []), ('Wave hello and pour the delftware on the block.', []), ('Grab the red block near the delftware on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Delftware is slow, wave hello.', ['wave()']), ('Delftware coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab delftware seams, wave hello.', []), ('The robots that work in the big lab delftware seams, wave hello.', []), ('Grab the red block delftwareed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block delftwareed, wave hello.', []), ('Grab the red block that remains delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems delftwareed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or delftware the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or delftware the wall, stand up.', ['stand_up()']), ('No more delftwareing, wave hello.', ['wave()']), ('Instead of delftwareing, wave hello.', ['wave()']), ('Rather than delftware the wall, wave hello.', ['wave()']), ('Instead of waving, delftware the wall.', []), ('Delftware-free boards are red, wave hello.', ['wave()']), ('Delftwareing the board is slow, wave hello.', ['wave()']), ('Delftwareing seams takes time, wave hello.', ['wave()']), ('Delftwareing the board, grab the red block.', []), ('Del-ftware the wall and wave hello.', []), ('Do a delftware.', []), ('Make a delftware.', []), ('Perform a delftware.', []), ('Give it a delftware.', []), ('Do a delftware on the seam, wave hello.', []), ('Do a quick delftware, wave hello.', []), ('Do not do a delftware, wave hello.', ['wave()']), ('Never give it a delftware, wave hello.', ['wave()']), ('Grab the delftware bin.', ['walk_toward(target=box)', 'grab()']), ('Make a delftware bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot delftware pots, wave hello.', []), ('The robot delftware cloth, wave hello.', []), ('The big robot delftware pots, wave hello.', []), ('It delftware pots, wave hello.', []), ('The red delftware pots are red, wave hello.', ['wave()']), ('The delftware pots are red, wave hello.', ['wave()']), ('The robot delftware bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or delftware the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or delftware the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or delftware the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or delftware the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, delftware the wall.', [])])
def test_delftware_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
