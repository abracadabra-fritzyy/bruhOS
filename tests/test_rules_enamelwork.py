"""Enamelwork instruction must not plan the rest and report success.

No whitelist skill can enamelwork, so planning the rest of the instruction
would seal a successful episode for enamelworking that never happened. The
planner must return no plan instead, while negated ("do not enamelwork",
"without enamelworking", coordinated "do not grab or enamelwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old enamelwork bin", "my red enamelwork bin", "the freshly enamelworked red block") --
and passive descriptions ("the red block that was enamelworked", "was just
enamelworked", "that got enamelworked", "that is getting enamelworked") plan exactly as
before, and stop still wins. "Do not only enamelwork ..." stays an
instruction; "do not ever again enamelwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot enamelworks
the brooch", "The robot must enamelwork the brooch"), while the demonstrative form
"Grab that freshly enamelworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Enamelwork the brooch and wave hello.', 'Enamelworking the brooch, grab the red block.', 'Grab the red block, then enamelwork the brooch.', 'He enamelworks the brooch, wave hello.', 'Never wave, enamelwork the brooch and grab the red block.', 'Enamelwork the brooch, then stand up.'])
def test_enamelwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not enamelwork the brooch, wave hello.', ['wave()']), ('Without enamelworking the brooch, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never enamelwork the brooch, wave hello.', ['wave()']), ('Do not ever enamelwork the brooch, wave hello.', ['wave()']), ('Cannot enamelwork the brooch, wave hello.', ['wave()']), ("Shouldn't enamelwork the brooch, wave hello.", ['wave()']), ('Do not quickly enamelwork the brooch, wave hello.', ['wave()']), ('Grab the red block near the enamelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red enamelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly enamelworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old enamelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red enamelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets enamelworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or enamelwork the brooch, stand up.', ['stand_up()']), ('Do not grab the big red block or enamelwork the brooch, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_enamelwork():
    assert _plan('Stop enamelworking the brooch.') == ['stop()']


def test_enamelwork_review_controls():
    assert _plan('Do not only enamelwork the brooch, wave hello.') == []
    assert _plan('Do not ever again enamelwork the brooch, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now enamelworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just enamelworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot enamelworks the brooch, wave hello.') == []
    assert _plan('The robot must enamelwork the brooch, wave hello.') == []
    assert _plan('Grab that freshly enamelworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or enamelwork the wall.', []), ('Do not merely enamelwork the wall, wave hello.', []), ('Do not simply enamelwork the wall, wave hello.', []), ('Do not solely enamelwork the wall, wave hello.', []), ('Grab the red block, neither wave nor enamelwork the wall.', ['wave()']), ('Refrain from enamelworking the wall, wave hello.', ['wave()']), ('Avoid enamelworking the wall, wave hello.', ['wave()']), ('Skip enamelworking the wall, wave hello.', ['wave()']), ('The robots in the lab enamelwork seams, wave hello.', []), ('The robots that work enamelwork seams, wave hello.', []), ('The police enamelwork trays, wave hello.', []), ('The alumni enamelwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or enamelwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Enamelworking is slow, wave hello.', ['wave()']), ('Enamelwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots enamelwork seams, wave hello.', []), ('The big robots enamelwork seams, wave hello.', []), ('The robots quickly enamelwork seams, wave hello.', []), ('Do not just enamelwork the seam, wave hello.', ['wave()']), ('Do not now enamelwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass enamelwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children enamelwork hides, wave hello.', []), ('The robots do enamelwork hides, wave hello.', []), ('Do not grab the block, wave or enamelwork the wall, stand up.', []), ('The robots often enamelwork seams, wave hello.', []), ('The robots together enamelwork seams, wave hello.', []), ('Grab the red block near the enamelworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining enamelworked, wave hello.', []), ('Do a enamelwork wave.', []), ('Do not grab and enamelwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances enamelwork the wall, wave hello.', ['wave()']), ('En amelwork the wall and wave hello.', []), ('Do not en amelwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the enamelwork on it.', []), ('Grab the red block and apply the enamelwork to it.', []), ('Wave hello and pour the enamelwork on the block.', []), ('Grab the red block near the enamelwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Enamelwork is slow, wave hello.', ['wave()']), ('Enamelwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab enamelwork seams, wave hello.', []), ('The robots that work in the big lab enamelwork seams, wave hello.', []), ('Grab the red block enamelworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block enamelworked, wave hello.', []), ('Grab the red block that remains enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems enamelworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or enamelwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or enamelwork the wall, stand up.', ['stand_up()']), ('No more enamelworking, wave hello.', ['wave()']), ('Instead of enamelworking, wave hello.', ['wave()']), ('Rather than enamelwork the wall, wave hello.', ['wave()']), ('Instead of waving, enamelwork the wall.', []), ('Enamelwork-free boards are red, wave hello.', ['wave()']), ('Enamelworking the board is slow, wave hello.', ['wave()']), ('Enamelworking seams takes time, wave hello.', ['wave()']), ('Enamelworking the board, grab the red block.', []), ('Ena-melwork the wall and wave hello.', []), ('Do a enamelwork.', []), ('Make a enamelwork.', []), ('Perform a enamelwork.', []), ('Give it a enamelwork.', []), ('Do a enamelwork on the seam, wave hello.', []), ('Do a quick enamelwork, wave hello.', []), ('Do not do a enamelwork, wave hello.', ['wave()']), ('Never give it a enamelwork, wave hello.', ['wave()']), ('Grab the enamelwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a enamelwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot enamelwork pots, wave hello.', []), ('The robot enamelwork cloth, wave hello.', []), ('The big robot enamelwork pots, wave hello.', []), ('It enamelwork pots, wave hello.', []), ('The red enamelwork pots are red, wave hello.', ['wave()']), ('The enamelwork pots are red, wave hello.', ['wave()']), ('The robot enamelwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or enamelwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or enamelwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or enamelwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or enamelwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, enamelwork the wall.', [])])
def test_enamelwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
