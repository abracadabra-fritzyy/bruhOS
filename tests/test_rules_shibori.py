"""Shibori instruction must not plan the rest and report success.

No whitelist skill can shibori, so planning the rest of the instruction
would seal a successful episode for shiboriing that never happened. The
planner must return no plan instead, while negated ("do not shibori",
"without shiboriing", coordinated "do not grab or shibori"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old shibori bin", "my red shibori bin", "the freshly shiboried red block") --
and passive descriptions ("the red block that was shiboried", "was just
shiboried", "that got shiboried", "that is getting shiboried") plan exactly as
before, and stop still wins. "Do not only shibori ..." stays an
instruction; "do not ever again shibori ..." does not. The noun
exemption never covers a subject verb phrase ("The robot shiboris
the cloth", "The robot must shibori the cloth"), while the demonstrative form
"Grab that freshly shiboried red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shibori the cloth and wave hello.', 'Shiboriing the cloth, grab the red block.', 'Grab the red block, then shibori the cloth.', 'He shiboris the cloth, wave hello.', 'Never wave, shibori the cloth and grab the red block.', 'Shibori the cloth, then stand up.'])
def test_shibori_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shibori the cloth, wave hello.', ['wave()']), ('Without shiboriing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shibori the cloth, wave hello.', ['wave()']), ('Do not ever shibori the cloth, wave hello.', ['wave()']), ('Cannot shibori the cloth, wave hello.', ['wave()']), ("Shouldn't shibori the cloth, wave hello.", ['wave()']), ('Do not quickly shibori the cloth, wave hello.', ['wave()']), ('Grab the red block near the shibori bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shibori bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shiboried red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old shibori bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shibori bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shiboried every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shibori the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or shibori the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shibori():
    assert _plan('Stop shiboriing the cloth.') == ['stop()']


def test_shibori_review_controls():
    assert _plan('Do not only shibori the cloth, wave hello.') == []
    assert _plan('Do not ever again shibori the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now shiboried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just shiboried.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot shiboris the cloth, wave hello.') == []
    assert _plan('The robot must shibori the cloth, wave hello.') == []
    assert _plan('Grab that freshly shiboried red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or shibori the wall.', []), ('Do not merely shibori the wall, wave hello.', []), ('Do not simply shibori the wall, wave hello.', []), ('Do not solely shibori the wall, wave hello.', []), ('Grab the red block, neither wave nor shibori the wall.', ['wave()']), ('Refrain from shiboriing the wall, wave hello.', ['wave()']), ('Avoid shiboriing the wall, wave hello.', ['wave()']), ('Skip shiboriing the wall, wave hello.', ['wave()']), ('The robots in the lab shibori seams, wave hello.', []), ('The robots that work shibori seams, wave hello.', []), ('The police shibori trays, wave hello.', []), ('The alumni shibori trays, wave hello.', []), ('Do not grab the big red block near the blue box or shibori the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Shiboriing is slow, wave hello.', ['wave()']), ('Shibori bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots shibori seams, wave hello.', []), ('The big robots shibori seams, wave hello.', []), ('The robots quickly shibori seams, wave hello.', []), ('Do not just shibori the seam, wave hello.', ['wave()']), ('Do not now shibori the seam, wave hello.', ['wave()']), ('Grab the red block near the glass shibori bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children shibori hides, wave hello.', []), ('The robots do shibori hides, wave hello.', []), ('Do not grab the block, wave or shibori the wall, stand up.', []), ('The robots often shibori seams, wave hello.', []), ('The robots together shibori seams, wave hello.', []), ('Grab the red block near the shiboris.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining shiboried, wave hello.', []), ('Do a shibori wave.', []), ('Do not grab and shibori the wall, wave hello.', ['wave()']), ('Do not under any circumstances shibori the wall, wave hello.', ['wave()']), ('Sh ibori the wall and wave hello.', []), ('Do not sh ibori the wall, wave hello.', ['wave()']), ('Grab the red block and use the shibori on it.', []), ('Grab the red block and apply the shibori to it.', []), ('Wave hello and pour the shibori on the block.', []), ('Grab the red block near the shibori on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Shibori is slow, wave hello.', ['wave()']), ('Shibori coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab shibori seams, wave hello.', []), ('The robots that work in the big lab shibori seams, wave hello.', []), ('Grab the red block shiboried yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block shiboried, wave hello.', []), ('Grab the red block that remains shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems shiboried.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or shibori the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or shibori the wall, stand up.', ['stand_up()']), ('No more shiboriing, wave hello.', ['wave()']), ('Instead of shiboriing, wave hello.', ['wave()']), ('Rather than shibori the wall, wave hello.', ['wave()']), ('Instead of waving, shibori the wall.', []), ('Shibori-free boards are red, wave hello.', ['wave()']), ('Shiboriing the board is slow, wave hello.', ['wave()']), ('Shiboriing seams takes time, wave hello.', ['wave()']), ('Shiboriing the board, grab the red block.', []), ('Shi-bori the wall and wave hello.', [])])
def test_shibori_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
