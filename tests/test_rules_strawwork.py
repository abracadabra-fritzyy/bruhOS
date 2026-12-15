"""Strawwork instruction must not plan the rest and report success.

No whitelist skill can strawwork, so planning the rest of the instruction
would seal a successful episode for strawworking that never happened. The
planner must return no plan instead, while negated ("do not strawwork",
"without strawworking", coordinated "do not grab or strawwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old strawwork bin", "my red strawwork bin", "the freshly strawworked red block") --
and passive descriptions ("the red block that was strawworked", "was just
strawworked", "that got strawworked", "that is getting strawworked") plan exactly as
before, and stop still wins. "Do not only strawwork ..." stays an
instruction; "do not ever again strawwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot strawworks
the mat", "The robot must strawwork the mat"), while the demonstrative form
"Grab that freshly strawworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Strawwork the mat and wave hello.', 'Strawworking the mat, grab the red block.', 'Grab the red block, then strawwork the mat.', 'He strawworks the mat, wave hello.', 'Never wave, strawwork the mat and grab the red block.', 'Strawwork the mat, then stand up.'])
def test_strawwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not strawwork the mat, wave hello.', ['wave()']), ('Without strawworking the mat, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never strawwork the mat, wave hello.', ['wave()']), ('Do not ever strawwork the mat, wave hello.', ['wave()']), ('Cannot strawwork the mat, wave hello.', ['wave()']), ("Shouldn't strawwork the mat, wave hello.", ['wave()']), ('Do not quickly strawwork the mat, wave hello.', ['wave()']), ('Grab the red block near the strawwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red strawwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly strawworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old strawwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red strawwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets strawworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or strawwork the mat, stand up.', ['stand_up()']), ('Do not grab the big red block or strawwork the mat, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_strawwork():
    assert _plan('Stop strawworking the mat.') == ['stop()']


def test_strawwork_review_controls():
    assert _plan('Do not only strawwork the mat, wave hello.') == []
    assert _plan('Do not ever again strawwork the mat, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now strawworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just strawworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot strawworks the mat, wave hello.') == []
    assert _plan('The robot must strawwork the mat, wave hello.') == []
    assert _plan('Grab that freshly strawworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or strawwork the wall.', []), ('Do not merely strawwork the wall, wave hello.', []), ('Do not simply strawwork the wall, wave hello.', []), ('Do not solely strawwork the wall, wave hello.', []), ('Grab the red block, neither wave nor strawwork the wall.', ['wave()']), ('Refrain from strawworking the wall, wave hello.', ['wave()']), ('Avoid strawworking the wall, wave hello.', ['wave()']), ('Skip strawworking the wall, wave hello.', ['wave()']), ('The robots in the lab strawwork seams, wave hello.', []), ('The robots that work strawwork seams, wave hello.', []), ('The police strawwork trays, wave hello.', []), ('The alumni strawwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or strawwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Strawworking is slow, wave hello.', ['wave()']), ('Strawwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots strawwork seams, wave hello.', []), ('The big robots strawwork seams, wave hello.', []), ('The robots quickly strawwork seams, wave hello.', []), ('Do not just strawwork the seam, wave hello.', ['wave()']), ('Do not now strawwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass strawwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children strawwork hides, wave hello.', []), ('The robots do strawwork hides, wave hello.', []), ('Do not grab the block, wave or strawwork the wall, stand up.', []), ('The robots often strawwork seams, wave hello.', []), ('The robots together strawwork seams, wave hello.', []), ('Grab the red block near the strawworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining strawworked, wave hello.', []), ('Do a strawwork wave.', []), ('Do not grab and strawwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances strawwork the wall, wave hello.', ['wave()']), ('St rawwork the wall and wave hello.', []), ('Do not st rawwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the strawwork on it.', []), ('Grab the red block and apply the strawwork to it.', []), ('Wave hello and pour the strawwork on the block.', []), ('Grab the red block near the strawwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Strawwork is slow, wave hello.', ['wave()']), ('Strawwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab strawwork seams, wave hello.', []), ('The robots that work in the big lab strawwork seams, wave hello.', []), ('Grab the red block strawworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block strawworked, wave hello.', []), ('Grab the red block that remains strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems strawworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or strawwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or strawwork the wall, stand up.', ['stand_up()']), ('No more strawworking, wave hello.', ['wave()']), ('Instead of strawworking, wave hello.', ['wave()']), ('Rather than strawwork the wall, wave hello.', ['wave()']), ('Instead of waving, strawwork the wall.', []), ('Strawwork-free boards are red, wave hello.', ['wave()']), ('Strawworking the board is slow, wave hello.', ['wave()']), ('Strawworking seams takes time, wave hello.', ['wave()']), ('Strawworking the board, grab the red block.', []), ('Str-awwork the wall and wave hello.', []), ('Do a strawwork.', []), ('Make a strawwork.', []), ('Perform a strawwork.', []), ('Give it a strawwork.', []), ('Do a strawwork on the seam, wave hello.', []), ('Do a quick strawwork, wave hello.', []), ('Do not do a strawwork, wave hello.', ['wave()']), ('Never give it a strawwork, wave hello.', ['wave()']), ('Grab the strawwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a strawwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot strawwork pots, wave hello.', []), ('The robot strawwork cloth, wave hello.', []), ('The big robot strawwork pots, wave hello.', []), ('It strawwork pots, wave hello.', []), ('The red strawwork pots are red, wave hello.', ['wave()']), ('The strawwork pots are red, wave hello.', ['wave()']), ('The robot strawwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or strawwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or strawwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or strawwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or strawwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, strawwork the wall.', [])])
def test_strawwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
