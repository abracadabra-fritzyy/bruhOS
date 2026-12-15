"""Runningstitch instruction must not plan the rest and report success.

No whitelist skill can runningstitch, so planning the rest of the instruction
would seal a successful episode for runningstitching that never happened. The
planner must return no plan instead, while negated ("do not runningstitch",
"without runningstitching", coordinated "do not grab or runningstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old runningstitch bin", "my red runningstitch bin", "the freshly runningstitched red block") --
and passive descriptions ("the red block that was runningstitched", "was just
runningstitched", "that got runningstitched", "that is getting runningstitched") plan exactly as
before, and stop still wins. "Do not only runningstitch ..." stays an
instruction; "do not ever again runningstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot runningstitches
the seam", "The robot must runningstitch the seam"), while the demonstrative form
"Grab that freshly runningstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Runningstitch the seam and wave hello.', 'Runningstitching the seam, grab the red block.', 'Grab the red block, then runningstitch the seam.', 'He runningstitches the seam, wave hello.', 'Never wave, runningstitch the seam and grab the red block.', 'Runningstitch the seam, then stand up.'])
def test_runningstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not runningstitch the seam, wave hello.', ['wave()']), ('Without runningstitching the seam, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never runningstitch the seam, wave hello.', ['wave()']), ('Do not ever runningstitch the seam, wave hello.', ['wave()']), ('Cannot runningstitch the seam, wave hello.', ['wave()']), ("Shouldn't runningstitch the seam, wave hello.", ['wave()']), ('Do not quickly runningstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the runningstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red runningstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly runningstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old runningstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red runningstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets runningstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or runningstitch the seam, stand up.', ['stand_up()']), ('Do not grab the big red block or runningstitch the seam, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_runningstitch():
    assert _plan('Stop runningstitching the seam.') == ['stop()']


def test_runningstitch_review_controls():
    assert _plan('Do not only runningstitch the seam, wave hello.') == []
    assert _plan('Do not ever again runningstitch the seam, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now runningstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just runningstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot runningstitches the seam, wave hello.') == []
    assert _plan('The robot must runningstitch the seam, wave hello.') == []
    assert _plan('Grab that freshly runningstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or runningstitch the wall.', []), ('Do not merely runningstitch the wall, wave hello.', []), ('Do not simply runningstitch the wall, wave hello.', []), ('Do not solely runningstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor runningstitch the wall.', ['wave()']), ('Refrain from runningstitching the wall, wave hello.', ['wave()']), ('Avoid runningstitching the wall, wave hello.', ['wave()']), ('Skip runningstitching the wall, wave hello.', ['wave()']), ('The robots in the lab runningstitch seams, wave hello.', []), ('The robots that work runningstitch seams, wave hello.', []), ('The police runningstitch trays, wave hello.', []), ('The alumni runningstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or runningstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently runningstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Runningstitching is slow, wave hello.', ['wave()']), ('Runningstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots runningstitch seams, wave hello.', []), ('The big robots runningstitch seams, wave hello.', []), ('The robots quickly runningstitch seams, wave hello.', []), ('Do not just runningstitch the seam, wave hello.', ['wave()']), ('Do not now runningstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass runningstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children runningstitch hides, wave hello.', []), ('The robots do runningstitch hides, wave hello.', []), ('Do not grab the block, wave or runningstitch the wall, stand up.', []), ('The robots often runningstitch seams, wave hello.', []), ('The robots together runningstitch seams, wave hello.', [])])
def test_runningstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
