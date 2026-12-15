"""Shino instruction must not plan the rest and report success.

No whitelist skill can shino, so planning the rest of the instruction
would seal a successful episode for shinoing that never happened. The
planner must return no plan instead, while negated ("do not shino",
"without shinoing", coordinated "do not grab or shino"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shino bin", "my red shino bin", "the freshly shinoed red block") --
and passive descriptions ("the red block that was shinoed", "was just
shinoed", "that got shinoed", "that is getting shinoed") plan exactly as
before, and stop still wins. "Do not only shino ..." stays an
instruction; "do not ever again shino ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shinos
the bowl", "The robot must shino the bowl"), while the demonstrative form
"Grab that freshly shinoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shino the bowl and wave hello.', 'Shinoing the bowl, grab the red block.', 'Grab the red block, then shino the bowl.', 'He shinos the bowl, wave hello.', 'Never wave, shino the bowl and grab the red block.', 'Shino the bowl, then stand up.'])
def test_shino_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shino the bowl, wave hello.', ['wave()']), ('Without shinoing the bowl, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shino the bowl, wave hello.', ['wave()']), ('Do not ever shino the bowl, wave hello.', ['wave()']), ('Cannot shino the bowl, wave hello.', ['wave()']), ("Shouldn't shino the bowl, wave hello.", ['wave()']), ('Do not quickly shino the bowl, wave hello.', ['wave()']), ('Grab the red block near the shino bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shino bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shinoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shino bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shino bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shinoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shino the bowl, stand up.', ['stand_up()']), ('Do not grab the big red block or shino the bowl, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shino():
    assert _plan('Stop shinoing the bowl.') == ['stop()']


def test_shino_review_controls():
    assert _plan('Do not only shino the bowl, wave hello.') == []
    assert _plan('Do not ever again shino the bowl, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shinoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shinoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shinos the bowl, wave hello.') == []
    assert _plan('The robot must shino the bowl, wave hello.') == []
    assert _plan('Grab that freshly shinoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shino the wall.', []), ('Do not merely shino the wall, wave hello.', []), ('Do not simply shino the wall, wave hello.', []), ('Do not solely shino the wall, wave hello.', []), ('Grab the red block, neither wave nor shino the wall.', ['wave()']), ('Refrain from shinoing the wall, wave hello.', ['wave()']), ('Avoid shinoing the wall, wave hello.', ['wave()']), ('Skip shinoing the wall, wave hello.', ['wave()']), ('The robots in the lab shino seams, wave hello.', []), ('The robots that work shino seams, wave hello.', []), ('The police shino trays, wave hello.', []), ('The alumni shino trays, wave hello.', []), ('Do not grab the big red block near the blue box or shino the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Shinoing is slow, wave hello.', ['wave()']), ('Shino bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shino seams, wave hello.', []), ('The big robots shino seams, wave hello.', []), ('The robots quickly shino seams, wave hello.', []), ('Do not just shino the seam, wave hello.', ['wave()']), ('Do not now shino the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shino bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shino hides, wave hello.', []), ('The robots do shino hides, wave hello.', []), ('Do not grab the block, wave or shino the wall, stand up.', []), ('The robots often shino seams, wave hello.', []), ('The robots together shino seams, wave hello.', []), ('Grab the red block near the shinos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining shinoed, wave hello.', []), ('Do a shino wave.', []), ('Do not grab and shino the wall, wave hello.', ['wave()']), ('Do not under any circumstances shino the wall, wave hello.', ['wave()']), ('Sh ino the wall and wave hello.', []), ('Do not sh ino the wall, wave hello.', ['wave()']), ('Grab the red block and use the shino on it.', []), ('Grab the red block and apply the shino to it.', []), ('Wave hello and pour the shino on the block.', []), ('Grab the red block near the shino on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Shino is slow, wave hello.', ['wave()']), ('Shino coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab shino seams, wave hello.', []), ('The robots that work in the big lab shino seams, wave hello.', []), ('Grab the red block shinoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block shinoed, wave hello.', []), ('Grab the red block that remains shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems shinoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or shino the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or shino the wall, stand up.', ['stand_up()']), ('No more shinoing, wave hello.', ['wave()']), ('Instead of shinoing, wave hello.', ['wave()']), ('Rather than shino the wall, wave hello.', ['wave()']), ('Instead of waving, shino the wall.', []), ('Shino-free boards are red, wave hello.', ['wave()']), ('Shinoing the board is slow, wave hello.', ['wave()']), ('Shinoing seams takes time, wave hello.', ['wave()']), ('Shinoing the board, grab the red block.', []), ('Shi-no the wall and wave hello.', []), ('Do a shino.', []), ('Make a shino.', []), ('Perform a shino.', []), ('Give it a shino.', []), ('Do a shino on the seam, wave hello.', []), ('Do a quick shino, wave hello.', []), ('Do not do a shino, wave hello.', ['wave()']), ('Never give it a shino, wave hello.', ['wave()']), ('Grab the shino bin.', ['walk_toward(target=box)', 'grab()']), ('Make a shino bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot shino pots, wave hello.', []), ('The robot shino cloth, wave hello.', []), ('The big robot shino pots, wave hello.', []), ('It shino pots, wave hello.', []), ('The red shino pots are red, wave hello.', ['wave()']), ('The shino pots are red, wave hello.', ['wave()']), ('The robot shino bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or shino the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or shino the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or shino the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or shino the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, shino the wall.', [])])
def test_shino_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
