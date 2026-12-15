"""Aquagravure instruction must not plan the rest and report success.

No whitelist skill can aquagravure, so planning the rest of the instruction
would seal a successful episode for aquagravuring that never happened. The
planner must return no plan instead, while negated ("do not aquagravure",
"without aquagravuring", coordinated "do not grab or aquagravure"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old aquagravure bin", "my red aquagravure bin", "the freshly aquagravured red block") --
and passive descriptions ("the red block that was aquagravured", "was just
aquagravured", "that got aquagravured", "that is getting aquagravured") plan exactly as
before, and stop still wins. "Do not only aquagravure ..." stays an
instruction; "do not ever again aquagravure ..." does not. The noun
exemption never covers a subject verb phrase ("The robot aquagravures
the plate", "The robot must aquagravure the plate"), while the demonstrative form
"Grab that freshly aquagravured red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Aquagravure the plate and wave hello.', 'Aquagravuring the plate, grab the red block.', 'Grab the red block, then aquagravure the plate.', 'He aquagravures the plate, wave hello.', 'Never wave, aquagravure the plate and grab the red block.', 'Aquagravure the plate, then stand up.'])
def test_aquagravure_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not aquagravure the plate, wave hello.', ['wave()']), ('Without aquagravuring the plate, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never aquagravure the plate, wave hello.', ['wave()']), ('Do not ever aquagravure the plate, wave hello.', ['wave()']), ('Cannot aquagravure the plate, wave hello.', ['wave()']), ("Shouldn't aquagravure the plate, wave hello.", ['wave()']), ('Do not quickly aquagravure the plate, wave hello.', ['wave()']), ('Grab the red block near the aquagravure bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red aquagravure bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly aquagravured red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old aquagravure bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red aquagravure bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets aquagravured every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or aquagravure the plate, stand up.', ['stand_up()']), ('Do not grab the big red block or aquagravure the plate, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_aquagravure():
    assert _plan('Stop aquagravuring the plate.') == ['stop()']


def test_aquagravure_review_controls():
    assert _plan('Do not only aquagravure the plate, wave hello.') == []
    assert _plan('Do not ever again aquagravure the plate, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now aquagravured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just aquagravured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot aquagravures the plate, wave hello.') == []
    assert _plan('The robot must aquagravure the plate, wave hello.') == []
    assert _plan('Grab that freshly aquagravured red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or aquagravure the wall.', []), ('Do not merely aquagravure the wall, wave hello.', []), ('Do not simply aquagravure the wall, wave hello.', []), ('Do not solely aquagravure the wall, wave hello.', []), ('Grab the red block, neither wave nor aquagravure the wall.', ['wave()']), ('Refrain from aquagravuring the wall, wave hello.', ['wave()']), ('Avoid aquagravuring the wall, wave hello.', ['wave()']), ('Skip aquagravuring the wall, wave hello.', ['wave()']), ('The robots in the lab aquagravure seams, wave hello.', []), ('The robots that work aquagravure seams, wave hello.', []), ('The police aquagravure trays, wave hello.', []), ('The alumni aquagravure trays, wave hello.', []), ('Do not grab the big red block near the blue box or aquagravure the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Aquagravuring is slow, wave hello.', ['wave()']), ('Aquagravure bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots aquagravure seams, wave hello.', []), ('The big robots aquagravure seams, wave hello.', []), ('The robots quickly aquagravure seams, wave hello.', []), ('Do not just aquagravure the seam, wave hello.', ['wave()']), ('Do not now aquagravure the seam, wave hello.', ['wave()']), ('Grab the red block near the glass aquagravure bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children aquagravure hides, wave hello.', []), ('The robots do aquagravure hides, wave hello.', []), ('Do not grab the block, wave or aquagravure the wall, stand up.', []), ('The robots often aquagravure seams, wave hello.', []), ('The robots together aquagravure seams, wave hello.', []), ('Grab the red block near the aquagravures.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining aquagravured, wave hello.', []), ('Do a aquagravure wave.', []), ('Do not grab and aquagravure the wall, wave hello.', ['wave()']), ('Do not under any circumstances aquagravure the wall, wave hello.', ['wave()']), ('Aq uagravure the wall and wave hello.', []), ('Do not aq uagravure the wall, wave hello.', ['wave()']), ('Grab the red block and use the aquagravure on it.', []), ('Grab the red block and apply the aquagravure to it.', []), ('Wave hello and pour the aquagravure on the block.', []), ('Grab the red block near the aquagravure on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Aquagravure is slow, wave hello.', ['wave()']), ('Aquagravure coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab aquagravure seams, wave hello.', []), ('The robots that work in the big lab aquagravure seams, wave hello.', []), ('Grab the red block aquagravured yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block aquagravured, wave hello.', []), ('Grab the red block that remains aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems aquagravured.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or aquagravure the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or aquagravure the wall, stand up.', ['stand_up()']), ('No more aquagravuring, wave hello.', ['wave()']), ('Instead of aquagravuring, wave hello.', ['wave()']), ('Rather than aquagravure the wall, wave hello.', ['wave()']), ('Instead of waving, aquagravure the wall.', []), ('Aquagravure-free boards are red, wave hello.', ['wave()']), ('Aquagravuring the board is slow, wave hello.', ['wave()']), ('Aquagravuring seams takes time, wave hello.', ['wave()']), ('Aquagravuring the board, grab the red block.', []), ('Aqu-agravure the wall and wave hello.', []), ('Do a aquagravure.', []), ('Make a aquagravure.', []), ('Perform a aquagravure.', []), ('Give it a aquagravure.', []), ('Do a aquagravure on the seam, wave hello.', []), ('Do a quick aquagravure, wave hello.', []), ('Do not do a aquagravure, wave hello.', ['wave()']), ('Never give it a aquagravure, wave hello.', ['wave()']), ('Grab the aquagravure bin.', ['walk_toward(target=box)', 'grab()']), ('Make a aquagravure bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot aquagravure pots, wave hello.', []), ('The robot aquagravure cloth, wave hello.', []), ('The big robot aquagravure pots, wave hello.', []), ('It aquagravure pots, wave hello.', []), ('The red aquagravure pots are red, wave hello.', ['wave()']), ('The aquagravure pots are red, wave hello.', ['wave()']), ('The robot aquagravure bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or aquagravure the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or aquagravure the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or aquagravure the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or aquagravure the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, aquagravure the wall.', [])])
def test_aquagravure_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
