"""Culture instruction must not plan the rest and report success.

No whitelist skill can culture, so planning the rest of the instruction
would seal a successful episode for culturing that never happened. The
planner must return no plan instead, while negated ("do not culture",
"without culturing", coordinated "do not grab or culture"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old culture bin", "my red culture bin", "the freshly cultured red block") --
and passive descriptions ("the red block that was cultured", "was just
cultured", "that got cultured", "that is getting cultured") plan exactly as
before, and stop still wins. "Do not only culture ..." stays an
instruction; "do not ever again culture ..." does not. The noun
exemption never covers a subject verb phrase ("The robot cultures
the milk", "The robot must culture the milk"), while the demonstrative form
"Grab that freshly cultured red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Culture the milk and wave hello.', 'Culturing the milk, grab the red block.', 'Grab the red block, then culture the milk.', 'He cultures the milk, wave hello.', 'Never wave, culture the milk and grab the red block.', 'Culture the milk, then stand up.'])
def test_culture_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not culture the milk, wave hello.', ['wave()']), ('Without culturing the milk, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never culture the milk, wave hello.', ['wave()']), ('Do not ever culture the milk, wave hello.', ['wave()']), ('Cannot culture the milk, wave hello.', ['wave()']), ("Shouldn't culture the milk, wave hello.", ['wave()']), ('Do not quickly culture the milk, wave hello.', ['wave()']), ('Grab the red block near the culture bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red culture bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly cultured red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old culture bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red culture bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets cultured every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or culture the milk, stand up.', ['stand_up()']), ('Do not grab the big red block or culture the milk, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_culture():
    assert _plan('Stop culturing the milk.') == ['stop()']


def test_culture_review_controls():
    assert _plan('Do not only culture the milk, wave hello.') == []
    assert _plan('Do not ever again culture the milk, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now cultured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just cultured.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot cultures the milk, wave hello.') == []
    assert _plan('The robot must culture the milk, wave hello.') == []
    assert _plan('Grab that freshly cultured red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or culture the wall.', []), ('Do not merely culture the wall, wave hello.', []), ('Do not simply culture the wall, wave hello.', []), ('Do not solely culture the wall, wave hello.', []), ('Grab the red block, neither wave nor culture the wall.', ['wave()']), ('Refrain from culturing the wall, wave hello.', ['wave()']), ('Avoid culturing the wall, wave hello.', ['wave()']), ('Skip culturing the wall, wave hello.', ['wave()']), ('The robots in the lab culture seams, wave hello.', []), ('The robots that work culture seams, wave hello.', []), ('The police culture trays, wave hello.', []), ('The alumni culture trays, wave hello.', []), ('Do not grab the big red block near the blue box or culture the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently cultured.', ['walk_toward(target=red_block)', 'grab()']), ('Culturing is slow, wave hello.', ['wave()']), ('Culture bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots culture seams, wave hello.', []), ('The big robots culture seams, wave hello.', []), ('The robots quickly culture seams, wave hello.', []), ('Do not just culture the seam, wave hello.', ['wave()']), ('Do not now culture the seam, wave hello.', ['wave()']), ('Grab the red block near the glass culture bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children culture hides, wave hello.', []), ('The robots do culture hides, wave hello.', []), ('Do not grab the block, wave or culture the wall, stand up.', []), ('The robots often culture seams, wave hello.', []), ('The robots together culture seams, wave hello.', [])])
def test_culture_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
