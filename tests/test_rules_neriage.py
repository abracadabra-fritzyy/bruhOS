"""Neriage instruction must not plan the rest and report success.

No whitelist skill can neriage, so planning the rest of the instruction
would seal a successful episode for neriageing that never happened. The
planner must return no plan instead, while negated ("do not neriage",
"without neriageing", coordinated "do not grab or neriage"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old neriage bin", "my red neriage bin", "the freshly neriageed red block") --
and passive descriptions ("the red block that was neriageed", "was just
neriageed", "that got neriageed", "that is getting neriageed") plan exactly as
before, and stop still wins. "Do not only neriage ..." stays an
instruction; "do not ever again neriage ..." does not. The noun
exemption never covers a subject verb phrase ("The robot neriages
the bowl", "The robot must neriage the bowl"), while the demonstrative form
"Grab that freshly neriageed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Neriage the bowl and wave hello.', 'Neriageing the bowl, grab the red block.', 'Grab the red block, then neriage the bowl.', 'He neriages the bowl, wave hello.', 'Never wave, neriage the bowl and grab the red block.', 'Neriage the bowl, then stand up.'])
def test_neriage_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not neriage the bowl, wave hello.', ['wave()']), ('Without neriageing the bowl, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never neriage the bowl, wave hello.', ['wave()']), ('Do not ever neriage the bowl, wave hello.', ['wave()']), ('Cannot neriage the bowl, wave hello.', ['wave()']), ("Shouldn't neriage the bowl, wave hello.", ['wave()']), ('Do not quickly neriage the bowl, wave hello.', ['wave()']), ('Grab the red block near the neriage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red neriage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly neriageed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old neriage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red neriage bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets neriageed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or neriage the bowl, stand up.', ['stand_up()']), ('Do not grab the big red block or neriage the bowl, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_neriage():
    assert _plan('Stop neriageing the bowl.') == ['stop()']


def test_neriage_review_controls():
    assert _plan('Do not only neriage the bowl, wave hello.') == []
    assert _plan('Do not ever again neriage the bowl, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now neriageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just neriageed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot neriages the bowl, wave hello.') == []
    assert _plan('The robot must neriage the bowl, wave hello.') == []
    assert _plan('Grab that freshly neriageed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or neriage the wall.', []), ('Do not merely neriage the wall, wave hello.', []), ('Do not simply neriage the wall, wave hello.', []), ('Do not solely neriage the wall, wave hello.', []), ('Grab the red block, neither wave nor neriage the wall.', ['wave()']), ('Refrain from neriageing the wall, wave hello.', ['wave()']), ('Avoid neriageing the wall, wave hello.', ['wave()']), ('Skip neriageing the wall, wave hello.', ['wave()']), ('The robots in the lab neriage seams, wave hello.', []), ('The robots that work neriage seams, wave hello.', []), ('The police neriage trays, wave hello.', []), ('The alumni neriage trays, wave hello.', []), ('Do not grab the big red block near the blue box or neriage the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Neriageing is slow, wave hello.', ['wave()']), ('Neriage bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots neriage seams, wave hello.', []), ('The big robots neriage seams, wave hello.', []), ('The robots quickly neriage seams, wave hello.', []), ('Do not just neriage the seam, wave hello.', ['wave()']), ('Do not now neriage the seam, wave hello.', ['wave()']), ('Grab the red block near the glass neriage bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children neriage hides, wave hello.', []), ('The robots do neriage hides, wave hello.', []), ('Do not grab the block, wave or neriage the wall, stand up.', []), ('The robots often neriage seams, wave hello.', []), ('The robots together neriage seams, wave hello.', []), ('Grab the red block near the neriages.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining neriageed, wave hello.', []), ('Do a neriage wave.', []), ('Do not grab and neriage the wall, wave hello.', ['wave()']), ('Do not under any circumstances neriage the wall, wave hello.', ['wave()']), ('Ne riage the wall and wave hello.', []), ('Do not ne riage the wall, wave hello.', ['wave()']), ('Grab the red block and use the neriage on it.', []), ('Grab the red block and apply the neriage to it.', []), ('Wave hello and pour the neriage on the block.', []), ('Grab the red block near the neriage on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Neriage is slow, wave hello.', ['wave()']), ('Neriage coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab neriage seams, wave hello.', []), ('The robots that work in the big lab neriage seams, wave hello.', []), ('Grab the red block neriageed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block neriageed, wave hello.', []), ('Grab the red block that remains neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems neriageed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or neriage the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or neriage the wall, stand up.', ['stand_up()']), ('No more neriageing, wave hello.', ['wave()']), ('Instead of neriageing, wave hello.', ['wave()']), ('Rather than neriage the wall, wave hello.', ['wave()']), ('Instead of waving, neriage the wall.', []), ('Neriage-free boards are red, wave hello.', ['wave()']), ('Neriageing the board is slow, wave hello.', ['wave()']), ('Neriageing seams takes time, wave hello.', ['wave()']), ('Neriageing the board, grab the red block.', []), ('Ner-iage the wall and wave hello.', []), ('Do a neriage.', []), ('Make a neriage.', []), ('Perform a neriage.', []), ('Give it a neriage.', []), ('Do a neriage on the seam, wave hello.', []), ('Do a quick neriage, wave hello.', []), ('Do not do a neriage, wave hello.', ['wave()']), ('Never give it a neriage, wave hello.', ['wave()']), ('Grab the neriage bin.', ['walk_toward(target=box)', 'grab()']), ('Make a neriage bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot neriage pots, wave hello.', []), ('The robot neriage cloth, wave hello.', []), ('The big robot neriage pots, wave hello.', []), ('It neriage pots, wave hello.', []), ('The red neriage pots are red, wave hello.', ['wave()']), ('The neriage pots are red, wave hello.', ['wave()']), ('The robot neriage bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or neriage the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or neriage the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or neriage the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or neriage the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, neriage the wall.', [])])
def test_neriage_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
