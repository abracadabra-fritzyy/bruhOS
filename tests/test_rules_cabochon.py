"""Cabochon instruction must not plan the rest and report success.

No whitelist skill can cabochon, so planning the rest of the instruction
would seal a successful episode for cabochoning that never happened. The
planner must return no plan instead, while negated ("do not cabochon",
"without cabochoning", coordinated "do not grab or cabochon"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old cabochon bin", "my red cabochon bin", "the freshly cabochoned red block") --
and passive descriptions ("the red block that was cabochoned", "was just
cabochoned", "that got cabochoned", "that is getting cabochoned") plan exactly as
before, and stop still wins. "Do not only cabochon ..." stays an
instruction; "do not ever again cabochon ..." does not. The noun
exemption never covers a subject verb phrase ("The robot cabochons
the gem", "The robot must cabochon the gem"), while the demonstrative form
"Grab that freshly cabochoned red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Cabochon the gem and wave hello.', 'Cabochoning the gem, grab the red block.', 'Grab the red block, then cabochon the gem.', 'He cabochons the gem, wave hello.', 'Never wave, cabochon the gem and grab the red block.', 'Cabochon the gem, then stand up.'])
def test_cabochon_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not cabochon the gem, wave hello.', ['wave()']), ('Without cabochoning the gem, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never cabochon the gem, wave hello.', ['wave()']), ('Do not ever cabochon the gem, wave hello.', ['wave()']), ('Cannot cabochon the gem, wave hello.', ['wave()']), ("Shouldn't cabochon the gem, wave hello.", ['wave()']), ('Do not quickly cabochon the gem, wave hello.', ['wave()']), ('Grab the red block near the cabochon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red cabochon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly cabochoned red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old cabochon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red cabochon bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets cabochoned every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or cabochon the gem, stand up.', ['stand_up()']), ('Do not grab the big red block or cabochon the gem, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_cabochon():
    assert _plan('Stop cabochoning the gem.') == ['stop()']


def test_cabochon_review_controls():
    assert _plan('Do not only cabochon the gem, wave hello.') == []
    assert _plan('Do not ever again cabochon the gem, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now cabochoned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just cabochoned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot cabochons the gem, wave hello.') == []
    assert _plan('The robot must cabochon the gem, wave hello.') == []
    assert _plan('Grab that freshly cabochoned red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or cabochon the wall.', []), ('Do not merely cabochon the wall, wave hello.', []), ('Do not simply cabochon the wall, wave hello.', []), ('Do not solely cabochon the wall, wave hello.', []), ('Grab the red block, neither wave nor cabochon the wall.', ['wave()']), ('Refrain from cabochoning the wall, wave hello.', ['wave()']), ('Avoid cabochoning the wall, wave hello.', ['wave()']), ('Skip cabochoning the wall, wave hello.', ['wave()']), ('The robots in the lab cabochon seams, wave hello.', []), ('The robots that work cabochon seams, wave hello.', []), ('The police cabochon trays, wave hello.', []), ('The alumni cabochon trays, wave hello.', []), ('Do not grab the big red block near the blue box or cabochon the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Cabochoning is slow, wave hello.', ['wave()']), ('Cabochon bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots cabochon seams, wave hello.', []), ('The big robots cabochon seams, wave hello.', []), ('The robots quickly cabochon seams, wave hello.', []), ('Do not just cabochon the seam, wave hello.', ['wave()']), ('Do not now cabochon the seam, wave hello.', ['wave()']), ('Grab the red block near the glass cabochon bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children cabochon hides, wave hello.', []), ('The robots do cabochon hides, wave hello.', []), ('Do not grab the block, wave or cabochon the wall, stand up.', []), ('The robots often cabochon seams, wave hello.', []), ('The robots together cabochon seams, wave hello.', []), ('Grab the red block near the cabochons.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining cabochoned, wave hello.', []), ('Do a cabochon wave.', []), ('Do not grab and cabochon the wall, wave hello.', ['wave()']), ('Do not under any circumstances cabochon the wall, wave hello.', ['wave()']), ('Ca bochon the wall and wave hello.', []), ('Do not ca bochon the wall, wave hello.', ['wave()']), ('Grab the red block and use the cabochon on it.', []), ('Grab the red block and apply the cabochon to it.', []), ('Wave hello and pour the cabochon on the block.', []), ('Grab the red block near the cabochon on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Cabochon is slow, wave hello.', ['wave()']), ('Cabochon coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab cabochon seams, wave hello.', []), ('The robots that work in the big lab cabochon seams, wave hello.', []), ('Grab the red block cabochoned yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block cabochoned, wave hello.', []), ('Grab the red block that remains cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems cabochoned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or cabochon the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or cabochon the wall, stand up.', ['stand_up()']), ('No more cabochoning, wave hello.', ['wave()']), ('Instead of cabochoning, wave hello.', ['wave()']), ('Rather than cabochon the wall, wave hello.', ['wave()']), ('Instead of waving, cabochon the wall.', []), ('Cabochon-free boards are red, wave hello.', ['wave()']), ('Cabochoning the board is slow, wave hello.', ['wave()']), ('Cabochoning seams takes time, wave hello.', ['wave()']), ('Cabochoning the board, grab the red block.', []), ('Cab-ochon the wall and wave hello.', []), ('Do a cabochon.', []), ('Make a cabochon.', []), ('Perform a cabochon.', []), ('Give it a cabochon.', []), ('Do a cabochon on the seam, wave hello.', []), ('Do a quick cabochon, wave hello.', []), ('Do not do a cabochon, wave hello.', ['wave()']), ('Never give it a cabochon, wave hello.', ['wave()']), ('Grab the cabochon bin.', ['walk_toward(target=box)', 'grab()']), ('Make a cabochon bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot cabochon pots, wave hello.', []), ('The robot cabochon cloth, wave hello.', []), ('The big robot cabochon pots, wave hello.', []), ('It cabochon pots, wave hello.', []), ('The red cabochon pots are red, wave hello.', ['wave()']), ('The cabochon pots are red, wave hello.', ['wave()']), ('The robot cabochon bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or cabochon the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or cabochon the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or cabochon the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or cabochon the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, cabochon the wall.', [])])
def test_cabochon_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
