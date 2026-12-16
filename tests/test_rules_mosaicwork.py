"""Mosaicwork instruction must not plan the rest and report success.

No whitelist skill can mosaicwork, so planning the rest of the instruction
would seal a successful episode for mosaicworking that never happened. The
planner must return no plan instead, while negated ("do not mosaicwork",
"without mosaicworking", coordinated "do not grab or mosaicwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old mosaicwork bin", "my red mosaicwork bin", "the freshly mosaicworked red block") --
and passive descriptions ("the red block that was mosaicworked", "was just
mosaicworked", "that got mosaicworked", "that is getting mosaicworked") plan exactly as
before, and stop still wins. "Do not only mosaicwork ..." stays an
instruction; "do not ever again mosaicwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot mosaicworks
the fountain", "The robot must mosaicwork the fountain"), while the demonstrative form
"Grab that freshly mosaicworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Mosaicwork the fountain and wave hello.', 'Mosaicworking the fountain, grab the red block.', 'Grab the red block, then mosaicwork the fountain.', 'He mosaicworks the fountain, wave hello.', 'Never wave, mosaicwork the fountain and grab the red block.', 'Mosaicwork the fountain, then stand up.'])
def test_mosaicwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not mosaicwork the fountain, wave hello.', ['wave()']), ('Without mosaicworking the fountain, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never mosaicwork the fountain, wave hello.', ['wave()']), ('Do not ever mosaicwork the fountain, wave hello.', ['wave()']), ('Cannot mosaicwork the fountain, wave hello.', ['wave()']), ("Shouldn't mosaicwork the fountain, wave hello.", ['wave()']), ('Do not quickly mosaicwork the fountain, wave hello.', ['wave()']), ('Grab the red block near the mosaicwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red mosaicwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly mosaicworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old mosaicwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red mosaicwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets mosaicworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or mosaicwork the fountain, stand up.', ['stand_up()']), ('Do not grab the big red block or mosaicwork the fountain, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_mosaicwork():
    assert _plan('Stop mosaicworking the fountain.') == ['stop()']


def test_mosaicwork_review_controls():
    assert _plan('Do not only mosaicwork the fountain, wave hello.') == []
    assert _plan('Do not ever again mosaicwork the fountain, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now mosaicworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just mosaicworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot mosaicworks the fountain, wave hello.') == []
    assert _plan('The robot must mosaicwork the fountain, wave hello.') == []
    assert _plan('Grab that freshly mosaicworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or mosaicwork the wall.', []), ('Do not merely mosaicwork the wall, wave hello.', []), ('Do not simply mosaicwork the wall, wave hello.', []), ('Do not solely mosaicwork the wall, wave hello.', []), ('Grab the red block, neither wave nor mosaicwork the wall.', ['wave()']), ('Refrain from mosaicworking the wall, wave hello.', ['wave()']), ('Avoid mosaicworking the wall, wave hello.', ['wave()']), ('Skip mosaicworking the wall, wave hello.', ['wave()']), ('The robots in the lab mosaicwork seams, wave hello.', []), ('The robots that work mosaicwork seams, wave hello.', []), ('The police mosaicwork trays, wave hello.', []), ('The alumni mosaicwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or mosaicwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Mosaicworking is slow, wave hello.', ['wave()']), ('Mosaicwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots mosaicwork seams, wave hello.', []), ('The big robots mosaicwork seams, wave hello.', []), ('The robots quickly mosaicwork seams, wave hello.', []), ('Do not just mosaicwork the seam, wave hello.', ['wave()']), ('Do not now mosaicwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass mosaicwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children mosaicwork hides, wave hello.', []), ('The robots do mosaicwork hides, wave hello.', []), ('Do not grab the block, wave or mosaicwork the wall, stand up.', []), ('The robots often mosaicwork seams, wave hello.', []), ('The robots together mosaicwork seams, wave hello.', []), ('Grab the red block near the mosaicworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining mosaicworked, wave hello.', []), ('Do a mosaicwork wave.', []), ('Do not grab and mosaicwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances mosaicwork the wall, wave hello.', ['wave()']), ('Mo saicwork the wall and wave hello.', []), ('Do not mo saicwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the mosaicwork on it.', []), ('Grab the red block and apply the mosaicwork to it.', []), ('Wave hello and pour the mosaicwork on the block.', []), ('Grab the red block near the mosaicwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Mosaicwork is slow, wave hello.', ['wave()']), ('Mosaicwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab mosaicwork seams, wave hello.', []), ('The robots that work in the big lab mosaicwork seams, wave hello.', []), ('Grab the red block mosaicworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block mosaicworked, wave hello.', []), ('Grab the red block that remains mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems mosaicworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or mosaicwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or mosaicwork the wall, stand up.', ['stand_up()']), ('No more mosaicworking, wave hello.', ['wave()']), ('Instead of mosaicworking, wave hello.', ['wave()']), ('Rather than mosaicwork the wall, wave hello.', ['wave()']), ('Instead of waving, mosaicwork the wall.', []), ('Mosaicwork-free boards are red, wave hello.', ['wave()']), ('Mosaicworking the board is slow, wave hello.', ['wave()']), ('Mosaicworking seams takes time, wave hello.', ['wave()']), ('Mosaicworking the board, grab the red block.', []), ('Mos-aicwork the wall and wave hello.', []), ('Do a mosaicwork.', []), ('Make a mosaicwork.', []), ('Perform a mosaicwork.', []), ('Give it a mosaicwork.', []), ('Do a mosaicwork on the seam, wave hello.', []), ('Do a quick mosaicwork, wave hello.', []), ('Do not do a mosaicwork, wave hello.', ['wave()']), ('Never give it a mosaicwork, wave hello.', ['wave()']), ('Grab the mosaicwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a mosaicwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot mosaicwork pots, wave hello.', []), ('The robot mosaicwork cloth, wave hello.', []), ('The big robot mosaicwork pots, wave hello.', []), ('It mosaicwork pots, wave hello.', []), ('The red mosaicwork pots are red, wave hello.', ['wave()']), ('The mosaicwork pots are red, wave hello.', ['wave()']), ('The robot mosaicwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or mosaicwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or mosaicwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or mosaicwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or mosaicwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, mosaicwork the wall.', [])])
def test_mosaicwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
