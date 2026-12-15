"""Plainweave instruction must not plan the rest and report success.

No whitelist skill can plainweave, so planning the rest of the instruction
would seal a successful episode for plainweaving that never happened. The
planner must return no plan instead, while negated ("do not plainweave",
"without plainweaving", coordinated "do not grab or plainweave"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old plainweave bin", "my red plainweave bin", "the freshly plainwoven red block") --
and passive descriptions ("the red block that was plainwoven", "was just
plainwoven", "that got plainwoven", "that is getting plainwoven") plan exactly as
before, and stop still wins. "Do not only plainweave ..." stays an
instruction; "do not ever again plainweave ..." does not. The noun
exemption never covers a subject verb phrase ("The robot plainweaves
the cloth", "The robot must plainweave the cloth"), while the demonstrative form
"Grab that freshly plainwoven red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Plainweave the cloth and wave hello.', 'Plainweaving the cloth, grab the red block.', 'Grab the red block, then plainweave the cloth.', 'He plainweaves the cloth, wave hello.', 'Never wave, plainweave the cloth and grab the red block.', 'Plainweave the cloth, then stand up.'])
def test_plainweave_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not plainweave the cloth, wave hello.', ['wave()']), ('Without plainweaving the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never plainweave the cloth, wave hello.', ['wave()']), ('Do not ever plainweave the cloth, wave hello.', ['wave()']), ('Cannot plainweave the cloth, wave hello.', ['wave()']), ("Shouldn't plainweave the cloth, wave hello.", ['wave()']), ('Do not quickly plainweave the cloth, wave hello.', ['wave()']), ('Grab the red block near the plainweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red plainweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly plainwoven red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old plainweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red plainweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets plainwoven every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or plainweave the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or plainweave the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_plainweave():
    assert _plan('Stop plainweaving the cloth.') == ['stop()']


def test_plainweave_review_controls():
    assert _plan('Do not only plainweave the cloth, wave hello.') == []
    assert _plan('Do not ever again plainweave the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now plainwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just plainwoven.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot plainweaves the cloth, wave hello.') == []
    assert _plan('The robot must plainweave the cloth, wave hello.') == []
    assert _plan('Grab that freshly plainwoven red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or plainweave the wall.', []), ('Do not merely plainweave the wall, wave hello.', []), ('Do not simply plainweave the wall, wave hello.', []), ('Do not solely plainweave the wall, wave hello.', []), ('Grab the red block, neither wave nor plainweave the wall.', ['wave()']), ('Refrain from plainweaving the wall, wave hello.', ['wave()']), ('Avoid plainweaving the wall, wave hello.', ['wave()']), ('Skip plainweaving the wall, wave hello.', ['wave()']), ('The robots in the lab plainweave seams, wave hello.', []), ('The robots that work plainweave seams, wave hello.', []), ('The police plainweave trays, wave hello.', []), ('The alumni plainweave trays, wave hello.', []), ('Do not grab the big red block near the blue box or plainweave the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently plainwoven.', ['walk_toward(target=red_block)', 'grab()']), ('Plainweaving is slow, wave hello.', ['wave()']), ('Plainweave bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots plainweave seams, wave hello.', []), ('The big robots plainweave seams, wave hello.', []), ('The robots quickly plainweave seams, wave hello.', []), ('Do not just plainweave the seam, wave hello.', ['wave()']), ('Do not now plainweave the seam, wave hello.', ['wave()']), ('Grab the red block near the glass plainweave bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children plainweave hides, wave hello.', []), ('The robots do plainweave hides, wave hello.', []), ('Do not grab the block, wave or plainweave the wall, stand up.', []), ('The robots often plainweave seams, wave hello.', []), ('The robots together plainweave seams, wave hello.', [])])
def test_plainweave_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
