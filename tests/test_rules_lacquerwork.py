"""Lacquerwork instruction must not plan the rest and report success.

No whitelist skill can lacquerwork, so planning the rest of the instruction
would seal a successful episode for lacquerworking that never happened. The
planner must return no plan instead, while negated ("do not lacquerwork",
"without lacquerworking", coordinated "do not grab or lacquerwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old lacquerwork bin", "my red lacquerwork bin", "the freshly lacquerworked red block") --
and passive descriptions ("the red block that was lacquerworked", "was just
lacquerworked", "that got lacquerworked", "that is getting lacquerworked") plan exactly as
before, and stop still wins. "Do not only lacquerwork ..." stays an
instruction; "do not ever again lacquerwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot lacquerworks
the box", "The robot must lacquerwork the box"), while the demonstrative form
"Grab that freshly lacquerworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Lacquerwork the box and wave hello.', 'Lacquerworking the box, grab the red block.', 'Grab the red block, then lacquerwork the box.', 'He lacquerworks the box, wave hello.', 'Never wave, lacquerwork the box and grab the red block.', 'Lacquerwork the box, then stand up.'])
def test_lacquerwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not lacquerwork the box, wave hello.', ['wave()']), ('Without lacquerworking the box, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never lacquerwork the box, wave hello.', ['wave()']), ('Do not ever lacquerwork the box, wave hello.', ['wave()']), ('Cannot lacquerwork the box, wave hello.', ['wave()']), ("Shouldn't lacquerwork the box, wave hello.", ['wave()']), ('Do not quickly lacquerwork the box, wave hello.', ['wave()']), ('Grab the red block near the lacquerwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red lacquerwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly lacquerworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old lacquerwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red lacquerwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets lacquerworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or lacquerwork the box, stand up.', ['stand_up()']), ('Do not grab the big red block or lacquerwork the box, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_lacquerwork():
    assert _plan('Stop lacquerworking the box.') == ['stop()']


def test_lacquerwork_review_controls():
    assert _plan('Do not only lacquerwork the box, wave hello.') == []
    assert _plan('Do not ever again lacquerwork the box, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now lacquerworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just lacquerworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot lacquerworks the box, wave hello.') == []
    assert _plan('The robot must lacquerwork the box, wave hello.') == []
    assert _plan('Grab that freshly lacquerworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or lacquerwork the wall.', []), ('Do not merely lacquerwork the wall, wave hello.', []), ('Do not simply lacquerwork the wall, wave hello.', []), ('Do not solely lacquerwork the wall, wave hello.', []), ('Grab the red block, neither wave nor lacquerwork the wall.', ['wave()']), ('Refrain from lacquerworking the wall, wave hello.', ['wave()']), ('Avoid lacquerworking the wall, wave hello.', ['wave()']), ('Skip lacquerworking the wall, wave hello.', ['wave()']), ('The robots in the lab lacquerwork seams, wave hello.', []), ('The robots that work lacquerwork seams, wave hello.', []), ('The police lacquerwork trays, wave hello.', []), ('The alumni lacquerwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or lacquerwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Lacquerworking is slow, wave hello.', ['wave()']), ('Lacquerwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots lacquerwork seams, wave hello.', []), ('The big robots lacquerwork seams, wave hello.', []), ('The robots quickly lacquerwork seams, wave hello.', []), ('Do not just lacquerwork the seam, wave hello.', ['wave()']), ('Do not now lacquerwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass lacquerwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children lacquerwork hides, wave hello.', []), ('The robots do lacquerwork hides, wave hello.', []), ('Do not grab the block, wave or lacquerwork the wall, stand up.', []), ('The robots often lacquerwork seams, wave hello.', []), ('The robots together lacquerwork seams, wave hello.', []), ('Grab the red block near the lacquerworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining lacquerworked, wave hello.', []), ('Do a lacquerwork wave.', []), ('Do not grab and lacquerwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances lacquerwork the wall, wave hello.', ['wave()']), ('La cquerwork the wall and wave hello.', []), ('Do not la cquerwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the lacquerwork on it.', []), ('Grab the red block and apply the lacquerwork to it.', []), ('Wave hello and pour the lacquerwork on the block.', []), ('Grab the red block near the lacquerwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Lacquerwork is slow, wave hello.', ['wave()']), ('Lacquerwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab lacquerwork seams, wave hello.', []), ('The robots that work in the big lab lacquerwork seams, wave hello.', []), ('Grab the red block lacquerworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block lacquerworked, wave hello.', []), ('Grab the red block that remains lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems lacquerworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or lacquerwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or lacquerwork the wall, stand up.', ['stand_up()']), ('No more lacquerworking, wave hello.', ['wave()']), ('Instead of lacquerworking, wave hello.', ['wave()']), ('Rather than lacquerwork the wall, wave hello.', ['wave()']), ('Instead of waving, lacquerwork the wall.', []), ('Lacquerwork-free boards are red, wave hello.', ['wave()']), ('Lacquerworking the board is slow, wave hello.', ['wave()']), ('Lacquerworking seams takes time, wave hello.', ['wave()']), ('Lacquerworking the board, grab the red block.', []), ('Lac-querwork the wall and wave hello.', []), ('Do a lacquerwork.', []), ('Make a lacquerwork.', []), ('Perform a lacquerwork.', []), ('Give it a lacquerwork.', []), ('Do a lacquerwork on the seam, wave hello.', []), ('Do a quick lacquerwork, wave hello.', []), ('Do not do a lacquerwork, wave hello.', ['wave()']), ('Never give it a lacquerwork, wave hello.', ['wave()']), ('Grab the lacquerwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a lacquerwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot lacquerwork pots, wave hello.', []), ('The robot lacquerwork cloth, wave hello.', []), ('The big robot lacquerwork pots, wave hello.', []), ('It lacquerwork pots, wave hello.', []), ('The red lacquerwork pots are red, wave hello.', ['wave()']), ('The lacquerwork pots are red, wave hello.', ['wave()']), ('The robot lacquerwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or lacquerwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or lacquerwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or lacquerwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or lacquerwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, lacquerwork the wall.', [])])
def test_lacquerwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
