"""Impasto instruction must not plan the rest and report success.

No whitelist skill can impasto, so planning the rest of the instruction
would seal a successful episode for impastoing that never happened. The
planner must return no plan instead, while negated ("do not impasto",
"without impastoing", coordinated "do not grab or impasto"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old impasto bin", "my red impasto bin", "the freshly impastoed red block") --
and passive descriptions ("the red block that was impastoed", "was just
impastoed", "that got impastoed", "that is getting impastoed") plan exactly as
before, and stop still wins. "Do not only impasto ..." stays an
instruction; "do not ever again impasto ..." does not. The noun
exemption never covers a subject verb phrase ("The robot impastos
the canvas", "The robot must impasto the canvas"), while the demonstrative form
"Grab that freshly impastoed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Impasto the canvas and wave hello.', 'Impastoing the canvas, grab the red block.', 'Grab the red block, then impasto the canvas.', 'He impastos the canvas, wave hello.', 'Never wave, impasto the canvas and grab the red block.', 'Impasto the canvas, then stand up.'])
def test_impasto_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not impasto the canvas, wave hello.', ['wave()']), ('Without impastoing the canvas, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never impasto the canvas, wave hello.', ['wave()']), ('Do not ever impasto the canvas, wave hello.', ['wave()']), ('Cannot impasto the canvas, wave hello.', ['wave()']), ("Shouldn't impasto the canvas, wave hello.", ['wave()']), ('Do not quickly impasto the canvas, wave hello.', ['wave()']), ('Grab the red block near the impasto bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red impasto bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly impastoed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old impasto bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red impasto bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets impastoed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or impasto the canvas, stand up.', ['stand_up()']), ('Do not grab the big red block or impasto the canvas, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_impasto():
    assert _plan('Stop impastoing the canvas.') == ['stop()']


def test_impasto_review_controls():
    assert _plan('Do not only impasto the canvas, wave hello.') == []
    assert _plan('Do not ever again impasto the canvas, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now impastoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just impastoed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot impastos the canvas, wave hello.') == []
    assert _plan('The robot must impasto the canvas, wave hello.') == []
    assert _plan('Grab that freshly impastoed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or impasto the wall.', []), ('Do not merely impasto the wall, wave hello.', []), ('Do not simply impasto the wall, wave hello.', []), ('Do not solely impasto the wall, wave hello.', []), ('Grab the red block, neither wave nor impasto the wall.', ['wave()']), ('Refrain from impastoing the wall, wave hello.', ['wave()']), ('Avoid impastoing the wall, wave hello.', ['wave()']), ('Skip impastoing the wall, wave hello.', ['wave()']), ('The robots in the lab impasto seams, wave hello.', []), ('The robots that work impasto seams, wave hello.', []), ('The police impasto trays, wave hello.', []), ('The alumni impasto trays, wave hello.', []), ('Do not grab the big red block near the blue box or impasto the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Impastoing is slow, wave hello.', ['wave()']), ('Impasto bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots impasto seams, wave hello.', []), ('The big robots impasto seams, wave hello.', []), ('The robots quickly impasto seams, wave hello.', []), ('Do not just impasto the seam, wave hello.', ['wave()']), ('Do not now impasto the seam, wave hello.', ['wave()']), ('Grab the red block near the glass impasto bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children impasto hides, wave hello.', []), ('The robots do impasto hides, wave hello.', []), ('Do not grab the block, wave or impasto the wall, stand up.', []), ('The robots often impasto seams, wave hello.', []), ('The robots together impasto seams, wave hello.', []), ('Grab the red block near the impastos.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining impastoed, wave hello.', []), ('Do a impasto wave.', []), ('Do not grab and impasto the wall, wave hello.', ['wave()']), ('Do not under any circumstances impasto the wall, wave hello.', ['wave()']), ('Im pasto the wall and wave hello.', []), ('Do not im pasto the wall, wave hello.', ['wave()']), ('Grab the red block and use the impasto on it.', []), ('Grab the red block and apply the impasto to it.', []), ('Wave hello and pour the impasto on the block.', []), ('Grab the red block near the impasto on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Impasto is slow, wave hello.', ['wave()']), ('Impasto coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab impasto seams, wave hello.', []), ('The robots that work in the big lab impasto seams, wave hello.', []), ('Grab the red block impastoed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block impastoed, wave hello.', []), ('Grab the red block that remains impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems impastoed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or impasto the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or impasto the wall, stand up.', ['stand_up()']), ('No more impastoing, wave hello.', ['wave()']), ('Instead of impastoing, wave hello.', ['wave()']), ('Rather than impasto the wall, wave hello.', ['wave()']), ('Instead of waving, impasto the wall.', []), ('Impasto-free boards are red, wave hello.', ['wave()']), ('Impastoing the board is slow, wave hello.', ['wave()']), ('Impastoing seams takes time, wave hello.', ['wave()']), ('Impastoing the board, grab the red block.', []), ('Imp-asto the wall and wave hello.', []), ('Do a impasto.', []), ('Make a impasto.', []), ('Perform a impasto.', []), ('Give it a impasto.', []), ('Do a impasto on the seam, wave hello.', []), ('Do a quick impasto, wave hello.', []), ('Do not do a impasto, wave hello.', ['wave()']), ('Never give it a impasto, wave hello.', ['wave()']), ('Grab the impasto bin.', ['walk_toward(target=box)', 'grab()']), ('Make a impasto bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot impasto pots, wave hello.', []), ('The robot impasto cloth, wave hello.', []), ('The big robot impasto pots, wave hello.', []), ('It impasto pots, wave hello.', []), ('The red impasto pots are red, wave hello.', ['wave()']), ('The impasto pots are red, wave hello.', ['wave()']), ('The robot impasto bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or impasto the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or impasto the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or impasto the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or impasto the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, impasto the wall.', [])])
def test_impasto_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
