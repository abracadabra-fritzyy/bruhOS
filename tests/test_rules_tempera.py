"""Tempera instruction must not plan the rest and report success.

No whitelist skill can tempera, so planning the rest of the instruction
would seal a successful episode for temperaing that never happened. The
planner must return no plan instead, while negated ("do not tempera",
"without temperaing", coordinated "do not grab or tempera"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tempera bin", "my red tempera bin", "the freshly temperaed red block") --
and passive descriptions ("the red block that was temperaed", "was just
temperaed", "that got temperaed", "that is getting temperaed") plan exactly as
before, and stop still wins. "Do not only tempera ..." stays an
instruction; "do not ever again tempera ..." does not. The noun
exemption never covers a subject verb phrase ("The robot temperas
the panel", "The robot must tempera the panel"), while the demonstrative form
"Grab that freshly temperaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tempera the panel and wave hello.', 'Temperaing the panel, grab the red block.', 'Grab the red block, then tempera the panel.', 'He temperas the panel, wave hello.', 'Never wave, tempera the panel and grab the red block.', 'Tempera the panel, then stand up.'])
def test_tempera_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tempera the panel, wave hello.', ['wave()']), ('Without temperaing the panel, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tempera the panel, wave hello.', ['wave()']), ('Do not ever tempera the panel, wave hello.', ['wave()']), ('Cannot tempera the panel, wave hello.', ['wave()']), ("Shouldn't tempera the panel, wave hello.", ['wave()']), ('Do not quickly tempera the panel, wave hello.', ['wave()']), ('Grab the red block near the tempera bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tempera bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly temperaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tempera bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tempera bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets temperaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tempera the panel, stand up.', ['stand_up()']), ('Do not grab the big red block or tempera the panel, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tempera():
    assert _plan('Stop temperaing the panel.') == ['stop()']


def test_tempera_review_controls():
    assert _plan('Do not only tempera the panel, wave hello.') == []
    assert _plan('Do not ever again tempera the panel, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now temperaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just temperaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot temperas the panel, wave hello.') == []
    assert _plan('The robot must tempera the panel, wave hello.') == []
    assert _plan('Grab that freshly temperaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tempera the wall.', []), ('Do not merely tempera the wall, wave hello.', []), ('Do not simply tempera the wall, wave hello.', []), ('Do not solely tempera the wall, wave hello.', []), ('Grab the red block, neither wave nor tempera the wall.', ['wave()']), ('Refrain from temperaing the wall, wave hello.', ['wave()']), ('Avoid temperaing the wall, wave hello.', ['wave()']), ('Skip temperaing the wall, wave hello.', ['wave()']), ('The robots in the lab tempera seams, wave hello.', []), ('The robots that work tempera seams, wave hello.', []), ('The police tempera trays, wave hello.', []), ('The alumni tempera trays, wave hello.', []), ('Do not grab the big red block near the blue box or tempera the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Temperaing is slow, wave hello.', ['wave()']), ('Tempera bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tempera seams, wave hello.', []), ('The big robots tempera seams, wave hello.', []), ('The robots quickly tempera seams, wave hello.', []), ('Do not just tempera the seam, wave hello.', ['wave()']), ('Do not now tempera the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tempera bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tempera hides, wave hello.', []), ('The robots do tempera hides, wave hello.', []), ('Do not grab the block, wave or tempera the wall, stand up.', []), ('The robots often tempera seams, wave hello.', []), ('The robots together tempera seams, wave hello.', []), ('Grab the red block near the temperas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining temperaed, wave hello.', []), ('Do a tempera wave.', []), ('Do not grab and tempera the wall, wave hello.', ['wave()']), ('Do not under any circumstances tempera the wall, wave hello.', ['wave()']), ('Te mpera the wall and wave hello.', []), ('Do not te mpera the wall, wave hello.', ['wave()']), ('Grab the red block and use the tempera on it.', []), ('Grab the red block and apply the tempera to it.', []), ('Wave hello and pour the tempera on the block.', []), ('Grab the red block near the tempera on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tempera is slow, wave hello.', ['wave()']), ('Tempera coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tempera seams, wave hello.', []), ('The robots that work in the big lab tempera seams, wave hello.', []), ('Grab the red block temperaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block temperaed, wave hello.', []), ('Grab the red block that remains temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems temperaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tempera the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tempera the wall, stand up.', ['stand_up()']), ('No more temperaing, wave hello.', ['wave()']), ('Instead of temperaing, wave hello.', ['wave()']), ('Rather than tempera the wall, wave hello.', ['wave()']), ('Instead of waving, tempera the wall.', []), ('Tempera-free boards are red, wave hello.', ['wave()']), ('Temperaing the board is slow, wave hello.', ['wave()']), ('Temperaing seams takes time, wave hello.', ['wave()']), ('Temperaing the board, grab the red block.', []), ('Tem-pera the wall and wave hello.', []), ('Do a tempera.', []), ('Make a tempera.', []), ('Perform a tempera.', []), ('Give it a tempera.', []), ('Do a tempera on the seam, wave hello.', []), ('Do a quick tempera, wave hello.', []), ('Do not do a tempera, wave hello.', ['wave()']), ('Never give it a tempera, wave hello.', ['wave()']), ('Grab the tempera bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tempera bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tempera pots, wave hello.', []), ('The robot tempera cloth, wave hello.', []), ('The big robot tempera pots, wave hello.', []), ('It tempera pots, wave hello.', []), ('The red tempera pots are red, wave hello.', ['wave()']), ('The tempera pots are red, wave hello.', ['wave()']), ('The robot tempera bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tempera the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tempera the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tempera the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tempera the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tempera the wall.', [])])
def test_tempera_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
