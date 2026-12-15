"""Tilework instruction must not plan the rest and report success.

No whitelist skill can tilework, so planning the rest of the instruction
would seal a successful episode for tileworking that never happened. The
planner must return no plan instead, while negated ("do not tilework",
"without tileworking", coordinated "do not grab or tilework"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tilework bin", "my red tilework bin", "the freshly tileworked red block") --
and passive descriptions ("the red block that was tileworked", "was just
tileworked", "that got tileworked", "that is getting tileworked") plan exactly as
before, and stop still wins. "Do not only tilework ..." stays an
instruction; "do not ever again tilework ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tileworks
the wall", "The robot must tilework the wall"), while the demonstrative form
"Grab that freshly tileworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tilework the wall and wave hello.', 'Tileworking the wall, grab the red block.', 'Grab the red block, then tilework the wall.', 'He tileworks the wall, wave hello.', 'Never wave, tilework the wall and grab the red block.', 'Tilework the wall, then stand up.'])
def test_tilework_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tilework the wall, wave hello.', ['wave()']), ('Without tileworking the wall, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tilework the wall, wave hello.', ['wave()']), ('Do not ever tilework the wall, wave hello.', ['wave()']), ('Cannot tilework the wall, wave hello.', ['wave()']), ("Shouldn't tilework the wall, wave hello.", ['wave()']), ('Do not quickly tilework the wall, wave hello.', ['wave()']), ('Grab the red block near the tilework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tilework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tileworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tilework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tilework bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tileworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tilework the wall, stand up.', ['stand_up()']), ('Do not grab the big red block or tilework the wall, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tilework():
    assert _plan('Stop tileworking the wall.') == ['stop()']


def test_tilework_review_controls():
    assert _plan('Do not only tilework the wall, wave hello.') == []
    assert _plan('Do not ever again tilework the wall, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tileworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tileworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tileworks the wall, wave hello.') == []
    assert _plan('The robot must tilework the wall, wave hello.') == []
    assert _plan('Grab that freshly tileworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tilework the wall.', []), ('Do not merely tilework the wall, wave hello.', []), ('Do not simply tilework the wall, wave hello.', []), ('Do not solely tilework the wall, wave hello.', []), ('Grab the red block, neither wave nor tilework the wall.', ['wave()']), ('Refrain from tileworking the wall, wave hello.', ['wave()']), ('Avoid tileworking the wall, wave hello.', ['wave()']), ('Skip tileworking the wall, wave hello.', ['wave()']), ('The robots in the lab tilework seams, wave hello.', []), ('The robots that work tilework seams, wave hello.', []), ('The police tilework trays, wave hello.', []), ('The alumni tilework trays, wave hello.', []), ('Do not grab the big red block near the blue box or tilework the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Tileworking is slow, wave hello.', ['wave()']), ('Tilework bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tilework seams, wave hello.', []), ('The big robots tilework seams, wave hello.', []), ('The robots quickly tilework seams, wave hello.', []), ('Do not just tilework the seam, wave hello.', ['wave()']), ('Do not now tilework the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tilework bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tilework hides, wave hello.', []), ('The robots do tilework hides, wave hello.', []), ('Do not grab the block, wave or tilework the wall, stand up.', []), ('The robots often tilework seams, wave hello.', []), ('The robots together tilework seams, wave hello.', []), ('Grab the red block near the tileworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tileworked, wave hello.', []), ('Do a tilework wave.', []), ('Do not grab and tilework the wall, wave hello.', ['wave()']), ('Do not under any circumstances tilework the wall, wave hello.', ['wave()']), ('Ti lework the wall and wave hello.', []), ('Do not ti lework the wall, wave hello.', ['wave()']), ('Grab the red block and use the tilework on it.', []), ('Grab the red block and apply the tilework to it.', []), ('Wave hello and pour the tilework on the block.', []), ('Grab the red block near the tilework on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tilework is slow, wave hello.', ['wave()']), ('Tilework coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tilework seams, wave hello.', []), ('The robots that work in the big lab tilework seams, wave hello.', []), ('Grab the red block tileworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tileworked, wave hello.', []), ('Grab the red block that remains tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tileworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tilework the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tilework the wall, stand up.', ['stand_up()']), ('No more tileworking, wave hello.', ['wave()']), ('Instead of tileworking, wave hello.', ['wave()']), ('Rather than tilework the wall, wave hello.', ['wave()']), ('Instead of waving, tilework the wall.', []), ('Tilework-free boards are red, wave hello.', ['wave()']), ('Tileworking the board is slow, wave hello.', ['wave()']), ('Tileworking seams takes time, wave hello.', ['wave()']), ('Tileworking the board, grab the red block.', []), ('Til-ework the wall and wave hello.', []), ('Do a tilework.', []), ('Make a tilework.', []), ('Perform a tilework.', []), ('Give it a tilework.', []), ('Do a tilework on the seam, wave hello.', []), ('Do a quick tilework, wave hello.', []), ('Do not do a tilework, wave hello.', ['wave()']), ('Never give it a tilework, wave hello.', ['wave()']), ('Grab the tilework bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tilework bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tilework pots, wave hello.', []), ('The robot tilework cloth, wave hello.', []), ('The big robot tilework pots, wave hello.', []), ('It tilework pots, wave hello.', []), ('The red tilework pots are red, wave hello.', ['wave()']), ('The tilework pots are red, wave hello.', ['wave()']), ('The robot tilework bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tilework the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tilework the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tilework the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tilework the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tilework the wall.', [])])
def test_tilework_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
