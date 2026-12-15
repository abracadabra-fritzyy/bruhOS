"""Raku instruction must not plan the rest and report success.

No whitelist skill can raku, so planning the rest of the instruction
would seal a successful episode for rakuing that never happened. The
planner must return no plan instead, while negated ("do not raku",
"without rakuing", coordinated "do not grab or raku"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old raku bin", "my red raku bin", "the freshly rakued red block") --
and passive descriptions ("the red block that was rakued", "was just
rakued", "that got rakued", "that is getting rakued") plan exactly as
before, and stop still wins. "Do not only raku ..." stays an
instruction; "do not ever again raku ..." does not. The noun
exemption never covers a subject verb phrase ("The robot rakus
the vase", "The robot must raku the vase"), while the demonstrative form
"Grab that freshly rakued red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Raku the vase and wave hello.', 'Rakuing the vase, grab the red block.', 'Grab the red block, then raku the vase.', 'He rakus the vase, wave hello.', 'Never wave, raku the vase and grab the red block.', 'Raku the vase, then stand up.'])
def test_raku_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not raku the vase, wave hello.', ['wave()']), ('Without rakuing the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never raku the vase, wave hello.', ['wave()']), ('Do not ever raku the vase, wave hello.', ['wave()']), ('Cannot raku the vase, wave hello.', ['wave()']), ("Shouldn't raku the vase, wave hello.", ['wave()']), ('Do not quickly raku the vase, wave hello.', ['wave()']), ('Grab the red block near the raku bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red raku bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly rakued red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old raku bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red raku bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets rakued every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or raku the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or raku the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_raku():
    assert _plan('Stop rakuing the vase.') == ['stop()']


def test_raku_review_controls():
    assert _plan('Do not only raku the vase, wave hello.') == []
    assert _plan('Do not ever again raku the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now rakued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just rakued.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot rakus the vase, wave hello.') == []
    assert _plan('The robot must raku the vase, wave hello.') == []
    assert _plan('Grab that freshly rakued red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or raku the wall.', []), ('Do not merely raku the wall, wave hello.', []), ('Do not simply raku the wall, wave hello.', []), ('Do not solely raku the wall, wave hello.', []), ('Do not grab or raku the wall, wave hello.', ['wave()']), ('Do not grab the big red block or raku the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor raku the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from rakuing the wall, wave hello.', ['wave()']), ('Avoid rakuing the wall, wave hello.', ['wave()']), ('Skip rakuing the wall, wave hello.', ['wave()']), ('The robots in the lab raku seams, wave hello.', []), ('The robots that work raku seams, wave hello.', []), ('The police raku trays, wave hello.', []), ('The alumni raku trays, wave hello.', []), ('Do not grab the big red block near the blue box or raku the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently rakued.', ['walk_toward(target=red_block)', 'grab()']), ('Rakuing is slow, wave hello.', ['wave()']), ('Raku bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots raku seams, wave hello.', []), ('The big robots raku seams, wave hello.', []), ('The robots quickly raku seams, wave hello.', []), ('Do not just raku the seam, wave hello.', ['wave()']), ('Do not now raku the seam, wave hello.', ['wave()']), ('Grab the red block near the glass raku bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children raku hides, wave hello.', []), ('The robots do raku hides, wave hello.', []), ('Do not grab the block, wave or raku the wall, stand up.', []), ('The robots often raku seams, wave hello.', []), ('The robots together raku seams, wave hello.', [])])
def test_raku_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
