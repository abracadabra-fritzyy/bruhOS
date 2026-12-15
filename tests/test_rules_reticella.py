"""Reticella instruction must not plan the rest and report success.

No whitelist skill can reticella, so planning the rest of the instruction
would seal a successful episode for reticellaing that never happened. The
planner must return no plan instead, while negated ("do not reticella",
"without reticellaing", coordinated "do not grab or reticella"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old reticella bin", "my red reticella bin", "the freshly reticellaed red block") --
and passive descriptions ("the red block that was reticellaed", "was just
reticellaed", "that got reticellaed", "that is getting reticellaed") plan exactly as
before, and stop still wins. "Do not only reticella ..." stays an
instruction; "do not ever again reticella ..." does not. The noun
exemption never covers a subject verb phrase ("The robot reticellas
the cloth", "The robot must reticella the cloth"), while the demonstrative form
"Grab that freshly reticellaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Reticella the cloth and wave hello.', 'Reticellaing the cloth, grab the red block.', 'Grab the red block, then reticella the cloth.', 'He reticellas the cloth, wave hello.', 'Never wave, reticella the cloth and grab the red block.', 'Reticella the cloth, then stand up.'])
def test_reticella_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not reticella the cloth, wave hello.', ['wave()']), ('Without reticellaing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never reticella the cloth, wave hello.', ['wave()']), ('Do not ever reticella the cloth, wave hello.', ['wave()']), ('Cannot reticella the cloth, wave hello.', ['wave()']), ("Shouldn't reticella the cloth, wave hello.", ['wave()']), ('Do not quickly reticella the cloth, wave hello.', ['wave()']), ('Grab the red block near the reticella bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red reticella bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly reticellaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old reticella bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red reticella bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets reticellaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or reticella the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or reticella the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_reticella():
    assert _plan('Stop reticellaing the cloth.') == ['stop()']


def test_reticella_review_controls():
    assert _plan('Do not only reticella the cloth, wave hello.') == []
    assert _plan('Do not ever again reticella the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now reticellaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just reticellaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot reticellas the cloth, wave hello.') == []
    assert _plan('The robot must reticella the cloth, wave hello.') == []
    assert _plan('Grab that freshly reticellaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or reticella the wall.', []), ('Do not merely reticella the wall, wave hello.', []), ('Do not simply reticella the wall, wave hello.', []), ('Do not solely reticella the wall, wave hello.', []), ('Grab the red block, neither wave nor reticella the wall.', ['wave()']), ('Refrain from reticellaing the wall, wave hello.', ['wave()']), ('Avoid reticellaing the wall, wave hello.', ['wave()']), ('Skip reticellaing the wall, wave hello.', ['wave()']), ('The robots in the lab reticella seams, wave hello.', []), ('The robots that work reticella seams, wave hello.', []), ('The police reticella trays, wave hello.', []), ('The alumni reticella trays, wave hello.', []), ('Do not grab the big red block near the blue box or reticella the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Reticellaing is slow, wave hello.', ['wave()']), ('Reticella bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots reticella seams, wave hello.', []), ('The big robots reticella seams, wave hello.', []), ('The robots quickly reticella seams, wave hello.', []), ('Do not just reticella the seam, wave hello.', ['wave()']), ('Do not now reticella the seam, wave hello.', ['wave()']), ('Grab the red block near the glass reticella bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children reticella hides, wave hello.', []), ('The robots do reticella hides, wave hello.', []), ('Do not grab the block, wave or reticella the wall, stand up.', []), ('The robots often reticella seams, wave hello.', []), ('The robots together reticella seams, wave hello.', []), ('Grab the red block near the reticellas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining reticellaed, wave hello.', []), ('Do a reticella wave.', []), ('Do not grab and reticella the wall, wave hello.', ['wave()']), ('Do not under any circumstances reticella the wall, wave hello.', ['wave()']), ('Re ticella the wall and wave hello.', []), ('Do not re ticella the wall, wave hello.', ['wave()']), ('Grab the red block and use the reticella on it.', []), ('Grab the red block and apply the reticella to it.', []), ('Wave hello and pour the reticella on the block.', []), ('Grab the red block near the reticella on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Reticella is slow, wave hello.', ['wave()']), ('Reticella coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab reticella seams, wave hello.', []), ('The robots that work in the big lab reticella seams, wave hello.', []), ('Grab the red block reticellaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block reticellaed, wave hello.', []), ('Grab the red block that remains reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems reticellaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or reticella the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or reticella the wall, stand up.', ['stand_up()']), ('No more reticellaing, wave hello.', ['wave()']), ('Instead of reticellaing, wave hello.', ['wave()']), ('Rather than reticella the wall, wave hello.', ['wave()']), ('Instead of waving, reticella the wall.', []), ('Reticella-free boards are red, wave hello.', ['wave()']), ('Reticellaing the board is slow, wave hello.', ['wave()']), ('Reticellaing seams takes time, wave hello.', ['wave()']), ('Reticellaing the board, grab the red block.', []), ('Ret-icella the wall and wave hello.', []), ('Do a reticella.', []), ('Make a reticella.', []), ('Perform a reticella.', []), ('Give it a reticella.', []), ('Do a reticella on the seam, wave hello.', []), ('Do a quick reticella, wave hello.', []), ('Do not do a reticella, wave hello.', ['wave()']), ('Never give it a reticella, wave hello.', ['wave()']), ('Grab the reticella bin.', ['walk_toward(target=box)', 'grab()']), ('Make a reticella bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot reticella pots, wave hello.', []), ('The robot reticella cloth, wave hello.', []), ('The big robot reticella pots, wave hello.', []), ('It reticella pots, wave hello.', []), ('The red reticella pots are red, wave hello.', ['wave()']), ('The reticella pots are red, wave hello.', ['wave()']), ('The robot reticella bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or reticella the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or reticella the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or reticella the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or reticella the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, reticella the wall.', [])])
def test_reticella_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
