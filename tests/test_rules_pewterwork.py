"""Pewterwork instruction must not plan the rest and report success.

No whitelist skill can pewterwork, so planning the rest of the instruction
would seal a successful episode for pewterworking that never happened. The
planner must return no plan instead, while negated ("do not pewterwork",
"without pewterworking", coordinated "do not grab or pewterwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old pewterwork bin", "my red pewterwork bin", "the freshly pewterworked red block") --
and passive descriptions ("the red block that was pewterworked", "was just
pewterworked", "that got pewterworked", "that is getting pewterworked") plan exactly as
before, and stop still wins. "Do not only pewterwork ..." stays an
instruction; "do not ever again pewterwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot pewterworks
the plate", "The robot must pewterwork the plate"), while the demonstrative form
"Grab that freshly pewterworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Pewterwork the plate and wave hello.', 'Pewterworking the plate, grab the red block.', 'Grab the red block, then pewterwork the plate.', 'He pewterworks the plate, wave hello.', 'Never wave, pewterwork the plate and grab the red block.', 'Pewterwork the plate, then stand up.'])
def test_pewterwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not pewterwork the plate, wave hello.', ['wave()']), ('Without pewterworking the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never pewterwork the plate, wave hello.', ['wave()']), ('Do not ever pewterwork the plate, wave hello.', ['wave()']), ('Cannot pewterwork the plate, wave hello.', ['wave()']), ("Shouldn't pewterwork the plate, wave hello.", ['wave()']), ('Do not quickly pewterwork the plate, wave hello.', ['wave()']), ('Grab the red block near the pewterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red pewterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly pewterworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old pewterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red pewterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets pewterworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or pewterwork the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or pewterwork the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_pewterwork():
    assert _plan('Stop pewterworking the plate.') == ['stop()']


def test_pewterwork_review_controls():
    assert _plan('Do not only pewterwork the plate, wave hello.') == []
    assert _plan('Do not ever again pewterwork the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now pewterworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just pewterworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot pewterworks the plate, wave hello.') == []
    assert _plan('The robot must pewterwork the plate, wave hello.') == []
    assert _plan('Grab that freshly pewterworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or pewterwork the wall.', []), ('Do not merely pewterwork the wall, wave hello.', []), ('Do not simply pewterwork the wall, wave hello.', []), ('Do not solely pewterwork the wall, wave hello.', []), ('Grab the red block, neither wave nor pewterwork the wall.', ['wave()']), ('Refrain from pewterworking the wall, wave hello.', ['wave()']), ('Avoid pewterworking the wall, wave hello.', ['wave()']), ('Skip pewterworking the wall, wave hello.', ['wave()']), ('The robots in the lab pewterwork seams, wave hello.', []), ('The robots that work pewterwork seams, wave hello.', []), ('The police pewterwork trays, wave hello.', []), ('The alumni pewterwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or pewterwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Pewterworking is slow, wave hello.', ['wave()']), ('Pewterwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots pewterwork seams, wave hello.', []), ('The big robots pewterwork seams, wave hello.', []), ('The robots quickly pewterwork seams, wave hello.', []), ('Do not just pewterwork the seam, wave hello.', ['wave()']), ('Do not now pewterwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass pewterwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children pewterwork hides, wave hello.', []), ('The robots do pewterwork hides, wave hello.', []), ('Do not grab the block, wave or pewterwork the wall, stand up.', []), ('The robots often pewterwork seams, wave hello.', []), ('The robots together pewterwork seams, wave hello.', []), ('Grab the red block near the pewterworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining pewterworked, wave hello.', []), ('Do a pewterwork wave.', []), ('Do not grab and pewterwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances pewterwork the wall, wave hello.', ['wave()']), ('Pe wterwork the wall and wave hello.', []), ('Do not pe wterwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the pewterwork on it.', []), ('Grab the red block and apply the pewterwork to it.', []), ('Wave hello and pour the pewterwork on the block.', []), ('Grab the red block near the pewterwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Pewterwork is slow, wave hello.', ['wave()']), ('Pewterwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab pewterwork seams, wave hello.', []), ('The robots that work in the big lab pewterwork seams, wave hello.', []), ('Grab the red block pewterworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block pewterworked, wave hello.', []), ('Grab the red block that remains pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems pewterworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or pewterwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or pewterwork the wall, stand up.', ['stand_up()']), ('No more pewterworking, wave hello.', ['wave()']), ('Instead of pewterworking, wave hello.', ['wave()']), ('Rather than pewterwork the wall, wave hello.', ['wave()']), ('Instead of waving, pewterwork the wall.', []), ('Pewterwork-free boards are red, wave hello.', ['wave()']), ('Pewterworking the board is slow, wave hello.', ['wave()']), ('Pewterworking seams takes time, wave hello.', ['wave()']), ('Pewterworking the board, grab the red block.', []), ('Pew-terwork the wall and wave hello.', []), ('Do a pewterwork.', []), ('Make a pewterwork.', []), ('Perform a pewterwork.', []), ('Give it a pewterwork.', []), ('Do a pewterwork on the seam, wave hello.', []), ('Do a quick pewterwork, wave hello.', []), ('Do not do a pewterwork, wave hello.', ['wave()']), ('Never give it a pewterwork, wave hello.', ['wave()']), ('Grab the pewterwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a pewterwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot pewterwork pots, wave hello.', []), ('The robot pewterwork cloth, wave hello.', []), ('The big robot pewterwork pots, wave hello.', []), ('It pewterwork pots, wave hello.', []), ('The red pewterwork pots are red, wave hello.', ['wave()']), ('The pewterwork pots are red, wave hello.', ['wave()']), ('The robot pewterwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or pewterwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or pewterwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or pewterwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or pewterwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, pewterwork the wall.', [])])
def test_pewterwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
