"""Bogolan instruction must not plan the rest and report success.

No whitelist skill can bogolan, so planning the rest of the instruction
would seal a successful episode for bogolaning that never happened. The
planner must return no plan instead, while negated ("do not bogolan",
"without bogolaning", coordinated "do not grab or bogolan"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old bogolan bin", "my red bogolan bin", "the freshly bogolaned red block") --
and passive descriptions ("the red block that was bogolaned", "was just
bogolaned", "that got bogolaned", "that is getting bogolaned") plan exactly as
before, and stop still wins. "Do not only bogolan ..." stays an
instruction; "do not ever again bogolan ..." does not. The noun
exemption never covers a subject verb phrase ("The robot bogolans
the cloth", "The robot must bogolan the cloth"), while the demonstrative form
"Grab that freshly bogolaned red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Bogolan the cloth and wave hello.', 'Bogolaning the cloth, grab the red block.', 'Grab the red block, then bogolan the cloth.', 'He bogolans the cloth, wave hello.', 'Never wave, bogolan the cloth and grab the red block.', 'Bogolan the cloth, then stand up.'])
def test_bogolan_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not bogolan the cloth, wave hello.', ['wave()']), ('Without bogolaning the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never bogolan the cloth, wave hello.', ['wave()']), ('Do not ever bogolan the cloth, wave hello.', ['wave()']), ('Cannot bogolan the cloth, wave hello.', ['wave()']), ("Shouldn't bogolan the cloth, wave hello.", ['wave()']), ('Do not quickly bogolan the cloth, wave hello.', ['wave()']), ('Grab the red block near the bogolan bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red bogolan bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly bogolaned red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old bogolan bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red bogolan bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets bogolaned every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or bogolan the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or bogolan the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_bogolan():
    assert _plan('Stop bogolaning the cloth.') == ['stop()']


def test_bogolan_review_controls():
    assert _plan('Do not only bogolan the cloth, wave hello.') == []
    assert _plan('Do not ever again bogolan the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now bogolaned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just bogolaned.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot bogolans the cloth, wave hello.') == []
    assert _plan('The robot must bogolan the cloth, wave hello.') == []
    assert _plan('Grab that freshly bogolaned red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or bogolan the wall.', []), ('Do not merely bogolan the wall, wave hello.', []), ('Do not simply bogolan the wall, wave hello.', []), ('Do not solely bogolan the wall, wave hello.', []), ('Grab the red block, neither wave nor bogolan the wall.', ['wave()']), ('Refrain from bogolaning the wall, wave hello.', ['wave()']), ('Avoid bogolaning the wall, wave hello.', ['wave()']), ('Skip bogolaning the wall, wave hello.', ['wave()']), ('The robots in the lab bogolan seams, wave hello.', []), ('The robots that work bogolan seams, wave hello.', []), ('The police bogolan trays, wave hello.', []), ('The alumni bogolan trays, wave hello.', []), ('Do not grab the big red block near the blue box or bogolan the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Bogolaning is slow, wave hello.', ['wave()']), ('Bogolan bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots bogolan seams, wave hello.', []), ('The big robots bogolan seams, wave hello.', []), ('The robots quickly bogolan seams, wave hello.', []), ('Do not just bogolan the seam, wave hello.', ['wave()']), ('Do not now bogolan the seam, wave hello.', ['wave()']), ('Grab the red block near the glass bogolan bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children bogolan hides, wave hello.', []), ('The robots do bogolan hides, wave hello.', []), ('Do not grab the block, wave or bogolan the wall, stand up.', []), ('The robots often bogolan seams, wave hello.', []), ('The robots together bogolan seams, wave hello.', []), ('Grab the red block near the bogolans.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining bogolaned, wave hello.', []), ('Do a bogolan wave.', []), ('Do not grab and bogolan the wall, wave hello.', ['wave()']), ('Do not under any circumstances bogolan the wall, wave hello.', ['wave()']), ('Bo golan the wall and wave hello.', []), ('Do not bo golan the wall, wave hello.', ['wave()']), ('Grab the red block and use the bogolan on it.', []), ('Grab the red block and apply the bogolan to it.', []), ('Wave hello and pour the bogolan on the block.', []), ('Grab the red block near the bogolan on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Bogolan is slow, wave hello.', ['wave()']), ('Bogolan coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab bogolan seams, wave hello.', []), ('The robots that work in the big lab bogolan seams, wave hello.', []), ('Grab the red block bogolaned yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block bogolaned, wave hello.', []), ('Grab the red block that remains bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems bogolaned.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or bogolan the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or bogolan the wall, stand up.', ['stand_up()']), ('No more bogolaning, wave hello.', ['wave()']), ('Instead of bogolaning, wave hello.', ['wave()']), ('Rather than bogolan the wall, wave hello.', ['wave()']), ('Instead of waving, bogolan the wall.', []), ('Bogolan-free boards are red, wave hello.', ['wave()']), ('Bogolaning the board is slow, wave hello.', ['wave()']), ('Bogolaning seams takes time, wave hello.', ['wave()']), ('Bogolaning the board, grab the red block.', []), ('Bog-olan the wall and wave hello.', []), ('Do a bogolan.', []), ('Make a bogolan.', []), ('Perform a bogolan.', []), ('Give it a bogolan.', []), ('Do a bogolan on the seam, wave hello.', []), ('Do a quick bogolan, wave hello.', []), ('Do not do a bogolan, wave hello.', ['wave()']), ('Never give it a bogolan, wave hello.', ['wave()']), ('Grab the bogolan bin.', ['walk_toward(target=box)', 'grab()']), ('Make a bogolan bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot bogolan pots, wave hello.', []), ('The robot bogolan cloth, wave hello.', []), ('The big robot bogolan pots, wave hello.', []), ('It bogolan pots, wave hello.', []), ('The red bogolan pots are red, wave hello.', ['wave()']), ('The bogolan pots are red, wave hello.', ['wave()']), ('The robot bogolan bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or bogolan the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or bogolan the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or bogolan the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or bogolan the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, bogolan the wall.', [])])
def test_bogolan_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
