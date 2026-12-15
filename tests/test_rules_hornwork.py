"""Hornwork instruction must not plan the rest and report success.

No whitelist skill can hornwork, so planning the rest of the instruction
would seal a successful episode for hornworking that never happened. The
planner must return no plan instead, while negated ("do not hornwork",
"without hornworking", coordinated "do not grab or hornwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old hornwork bin", "my red hornwork bin", "the freshly hornworked red block") --
and passive descriptions ("the red block that was hornworked", "was just
hornworked", "that got hornworked", "that is getting hornworked") plan exactly as
before, and stop still wins. "Do not only hornwork ..." stays an
instruction; "do not ever again hornwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot hornworks
the comb", "The robot must hornwork the comb"), while the demonstrative form
"Grab that freshly hornworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Hornwork the comb and wave hello.', 'Hornworking the comb, grab the red block.', 'Grab the red block, then hornwork the comb.', 'He hornworks the comb, wave hello.', 'Never wave, hornwork the comb and grab the red block.', 'Hornwork the comb, then stand up.'])
def test_hornwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not hornwork the comb, wave hello.', ['wave()']), ('Without hornworking the comb, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never hornwork the comb, wave hello.', ['wave()']), ('Do not ever hornwork the comb, wave hello.', ['wave()']), ('Cannot hornwork the comb, wave hello.', ['wave()']), ("Shouldn't hornwork the comb, wave hello.", ['wave()']), ('Do not quickly hornwork the comb, wave hello.', ['wave()']), ('Grab the red block near the hornwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red hornwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly hornworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old hornwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red hornwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets hornworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or hornwork the comb, stand up.', ['stand_up()']), ('Do not grab the big red block or hornwork the comb, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_hornwork():
    assert _plan('Stop hornworking the comb.') == ['stop()']


def test_hornwork_review_controls():
    assert _plan('Do not only hornwork the comb, wave hello.') == []
    assert _plan('Do not ever again hornwork the comb, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now hornworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just hornworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot hornworks the comb, wave hello.') == []
    assert _plan('The robot must hornwork the comb, wave hello.') == []
    assert _plan('Grab that freshly hornworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or hornwork the wall.', []), ('Do not merely hornwork the wall, wave hello.', []), ('Do not simply hornwork the wall, wave hello.', []), ('Do not solely hornwork the wall, wave hello.', []), ('Grab the red block, neither wave nor hornwork the wall.', ['wave()']), ('Refrain from hornworking the wall, wave hello.', ['wave()']), ('Avoid hornworking the wall, wave hello.', ['wave()']), ('Skip hornworking the wall, wave hello.', ['wave()']), ('The robots in the lab hornwork seams, wave hello.', []), ('The robots that work hornwork seams, wave hello.', []), ('The police hornwork trays, wave hello.', []), ('The alumni hornwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or hornwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Hornworking is slow, wave hello.', ['wave()']), ('Hornwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots hornwork seams, wave hello.', []), ('The big robots hornwork seams, wave hello.', []), ('The robots quickly hornwork seams, wave hello.', []), ('Do not just hornwork the seam, wave hello.', ['wave()']), ('Do not now hornwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass hornwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children hornwork hides, wave hello.', []), ('The robots do hornwork hides, wave hello.', []), ('Do not grab the block, wave or hornwork the wall, stand up.', []), ('The robots often hornwork seams, wave hello.', []), ('The robots together hornwork seams, wave hello.', []), ('Grab the red block near the hornworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining hornworked, wave hello.', []), ('Do a hornwork wave.', []), ('Do not grab and hornwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances hornwork the wall, wave hello.', ['wave()']), ('Ho rnwork the wall and wave hello.', []), ('Do not ho rnwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the hornwork on it.', []), ('Grab the red block and apply the hornwork to it.', []), ('Wave hello and pour the hornwork on the block.', []), ('Grab the red block near the hornwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Hornwork is slow, wave hello.', ['wave()']), ('Hornwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab hornwork seams, wave hello.', []), ('The robots that work in the big lab hornwork seams, wave hello.', []), ('Grab the red block hornworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block hornworked, wave hello.', []), ('Grab the red block that remains hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems hornworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or hornwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or hornwork the wall, stand up.', ['stand_up()']), ('No more hornworking, wave hello.', ['wave()']), ('Instead of hornworking, wave hello.', ['wave()']), ('Rather than hornwork the wall, wave hello.', ['wave()']), ('Instead of waving, hornwork the wall.', []), ('Hornwork-free boards are red, wave hello.', ['wave()']), ('Hornworking the board is slow, wave hello.', ['wave()']), ('Hornworking seams takes time, wave hello.', ['wave()']), ('Hornworking the board, grab the red block.', []), ('Hor-nwork the wall and wave hello.', []), ('Do a hornwork.', []), ('Make a hornwork.', []), ('Perform a hornwork.', []), ('Give it a hornwork.', []), ('Do a hornwork on the seam, wave hello.', []), ('Do a quick hornwork, wave hello.', []), ('Do not do a hornwork, wave hello.', ['wave()']), ('Never give it a hornwork, wave hello.', ['wave()']), ('Grab the hornwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a hornwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot hornwork pots, wave hello.', []), ('The robot hornwork cloth, wave hello.', []), ('The big robot hornwork pots, wave hello.', []), ('It hornwork pots, wave hello.', []), ('The red hornwork pots are red, wave hello.', ['wave()']), ('The hornwork pots are red, wave hello.', ['wave()']), ('The robot hornwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or hornwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or hornwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or hornwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or hornwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, hornwork the wall.', [])])
def test_hornwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
