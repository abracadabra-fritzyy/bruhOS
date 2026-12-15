"""Nerikomi instruction must not plan the rest and report success.

No whitelist skill can nerikomi, so planning the rest of the instruction
would seal a successful episode for nerikomiing that never happened. The
planner must return no plan instead, while negated ("do not nerikomi",
"without nerikomiing", coordinated "do not grab or nerikomi"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old nerikomi bin", "my red nerikomi bin", "the freshly nerikomied red block") --
and passive descriptions ("the red block that was nerikomied", "was just
nerikomied", "that got nerikomied", "that is getting nerikomied") plan exactly as
before, and stop still wins. "Do not only nerikomi ..." stays an
instruction; "do not ever again nerikomi ..." does not. The noun
exemption never covers a subject verb phrase ("The robot nerikomis
the pot", "The robot must nerikomi the pot"), while the demonstrative form
"Grab that freshly nerikomied red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Nerikomi the pot and wave hello.', 'Nerikomiing the pot, grab the red block.', 'Grab the red block, then nerikomi the pot.', 'He nerikomis the pot, wave hello.', 'Never wave, nerikomi the pot and grab the red block.', 'Nerikomi the pot, then stand up.'])
def test_nerikomi_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not nerikomi the pot, wave hello.', ['wave()']), ('Without nerikomiing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never nerikomi the pot, wave hello.', ['wave()']), ('Do not ever nerikomi the pot, wave hello.', ['wave()']), ('Cannot nerikomi the pot, wave hello.', ['wave()']), ("Shouldn't nerikomi the pot, wave hello.", ['wave()']), ('Do not quickly nerikomi the pot, wave hello.', ['wave()']), ('Grab the red block near the nerikomi bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red nerikomi bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly nerikomied red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old nerikomi bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red nerikomi bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets nerikomied every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or nerikomi the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or nerikomi the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_nerikomi():
    assert _plan('Stop nerikomiing the pot.') == ['stop()']


def test_nerikomi_review_controls():
    assert _plan('Do not only nerikomi the pot, wave hello.') == []
    assert _plan('Do not ever again nerikomi the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now nerikomied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just nerikomied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot nerikomis the pot, wave hello.') == []
    assert _plan('The robot must nerikomi the pot, wave hello.') == []
    assert _plan('Grab that freshly nerikomied red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or nerikomi the wall.', []), ('Do not merely nerikomi the wall, wave hello.', []), ('Do not simply nerikomi the wall, wave hello.', []), ('Do not solely nerikomi the wall, wave hello.', []), ('Grab the red block, neither wave nor nerikomi the wall.', ['wave()']), ('Refrain from nerikomiing the wall, wave hello.', ['wave()']), ('Avoid nerikomiing the wall, wave hello.', ['wave()']), ('Skip nerikomiing the wall, wave hello.', ['wave()']), ('The robots in the lab nerikomi seams, wave hello.', []), ('The robots that work nerikomi seams, wave hello.', []), ('The police nerikomi trays, wave hello.', []), ('The alumni nerikomi trays, wave hello.', []), ('Do not grab the big red block near the blue box or nerikomi the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Nerikomiing is slow, wave hello.', ['wave()']), ('Nerikomi bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots nerikomi seams, wave hello.', []), ('The big robots nerikomi seams, wave hello.', []), ('The robots quickly nerikomi seams, wave hello.', []), ('Do not just nerikomi the seam, wave hello.', ['wave()']), ('Do not now nerikomi the seam, wave hello.', ['wave()']), ('Grab the red block near the glass nerikomi bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children nerikomi hides, wave hello.', []), ('The robots do nerikomi hides, wave hello.', []), ('Do not grab the block, wave or nerikomi the wall, stand up.', []), ('The robots often nerikomi seams, wave hello.', []), ('The robots together nerikomi seams, wave hello.', []), ('Grab the red block near the nerikomis.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining nerikomied, wave hello.', []), ('Do a nerikomi wave.', []), ('Do not grab and nerikomi the wall, wave hello.', ['wave()']), ('Do not under any circumstances nerikomi the wall, wave hello.', ['wave()']), ('Ne rikomi the wall and wave hello.', []), ('Do not ne rikomi the wall, wave hello.', ['wave()']), ('Grab the red block and use the nerikomi on it.', []), ('Grab the red block and apply the nerikomi to it.', []), ('Wave hello and pour the nerikomi on the block.', []), ('Grab the red block near the nerikomi on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Nerikomi is slow, wave hello.', ['wave()']), ('Nerikomi coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab nerikomi seams, wave hello.', []), ('The robots that work in the big lab nerikomi seams, wave hello.', []), ('Grab the red block nerikomied yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block nerikomied, wave hello.', []), ('Grab the red block that remains nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems nerikomied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or nerikomi the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or nerikomi the wall, stand up.', ['stand_up()']), ('No more nerikomiing, wave hello.', ['wave()']), ('Instead of nerikomiing, wave hello.', ['wave()']), ('Rather than nerikomi the wall, wave hello.', ['wave()']), ('Instead of waving, nerikomi the wall.', []), ('Nerikomi-free boards are red, wave hello.', ['wave()']), ('Nerikomiing the board is slow, wave hello.', ['wave()']), ('Nerikomiing seams takes time, wave hello.', ['wave()']), ('Nerikomiing the board, grab the red block.', []), ('Ner-ikomi the wall and wave hello.', []), ('Do a nerikomi.', []), ('Make a nerikomi.', []), ('Perform a nerikomi.', []), ('Give it a nerikomi.', []), ('Do a nerikomi on the seam, wave hello.', []), ('Do a quick nerikomi, wave hello.', []), ('Do not do a nerikomi, wave hello.', ['wave()']), ('Never give it a nerikomi, wave hello.', ['wave()']), ('Grab the nerikomi bin.', ['walk_toward(target=box)', 'grab()']), ('Make a nerikomi bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot nerikomi pots, wave hello.', []), ('The robot nerikomi cloth, wave hello.', []), ('The big robot nerikomi pots, wave hello.', []), ('It nerikomi pots, wave hello.', []), ('The red nerikomi pots are red, wave hello.', ['wave()']), ('The nerikomi pots are red, wave hello.', ['wave()']), ('The robot nerikomi bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or nerikomi the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or nerikomi the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or nerikomi the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or nerikomi the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, nerikomi the wall.', [])])
def test_nerikomi_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
