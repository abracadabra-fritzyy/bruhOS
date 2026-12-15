"""Anagama instruction must not plan the rest and report success.

No whitelist skill can anagama, so planning the rest of the instruction
would seal a successful episode for anagamaing that never happened. The
planner must return no plan instead, while negated ("do not anagama",
"without anagamaing", coordinated "do not grab or anagama"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old anagama bin", "my red anagama bin", "the freshly anagamaed red block") --
and passive descriptions ("the red block that was anagamaed", "was just
anagamaed", "that got anagamaed", "that is getting anagamaed") plan exactly as
before, and stop still wins. "Do not only anagama ..." stays an
instruction; "do not ever again anagama ..." does not. The noun
exemption never covers a subject verb phrase ("The robot anagamas
the vase", "The robot must anagama the vase"), while the demonstrative form
"Grab that freshly anagamaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Anagama the vase and wave hello.', 'Anagamaing the vase, grab the red block.', 'Grab the red block, then anagama the vase.', 'He anagamas the vase, wave hello.', 'Never wave, anagama the vase and grab the red block.', 'Anagama the vase, then stand up.'])
def test_anagama_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not anagama the vase, wave hello.', ['wave()']), ('Without anagamaing the vase, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never anagama the vase, wave hello.', ['wave()']), ('Do not ever anagama the vase, wave hello.', ['wave()']), ('Cannot anagama the vase, wave hello.', ['wave()']), ("Shouldn't anagama the vase, wave hello.", ['wave()']), ('Do not quickly anagama the vase, wave hello.', ['wave()']), ('Grab the red block near the anagama bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red anagama bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly anagamaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old anagama bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red anagama bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets anagamaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or anagama the vase, stand up.', ['stand_up()']), ('Do not grab the big red block or anagama the vase, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_anagama():
    assert _plan('Stop anagamaing the vase.') == ['stop()']


def test_anagama_review_controls():
    assert _plan('Do not only anagama the vase, wave hello.') == []
    assert _plan('Do not ever again anagama the vase, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now anagamaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just anagamaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot anagamas the vase, wave hello.') == []
    assert _plan('The robot must anagama the vase, wave hello.') == []
    assert _plan('Grab that freshly anagamaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or anagama the wall.', []), ('Do not merely anagama the wall, wave hello.', []), ('Do not simply anagama the wall, wave hello.', []), ('Do not solely anagama the wall, wave hello.', []), ('Grab the red block, neither wave nor anagama the wall.', ['wave()']), ('Refrain from anagamaing the wall, wave hello.', ['wave()']), ('Avoid anagamaing the wall, wave hello.', ['wave()']), ('Skip anagamaing the wall, wave hello.', ['wave()']), ('The robots in the lab anagama seams, wave hello.', []), ('The robots that work anagama seams, wave hello.', []), ('The police anagama trays, wave hello.', []), ('The alumni anagama trays, wave hello.', []), ('Do not grab the big red block near the blue box or anagama the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Anagamaing is slow, wave hello.', ['wave()']), ('Anagama bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots anagama seams, wave hello.', []), ('The big robots anagama seams, wave hello.', []), ('The robots quickly anagama seams, wave hello.', []), ('Do not just anagama the seam, wave hello.', ['wave()']), ('Do not now anagama the seam, wave hello.', ['wave()']), ('Grab the red block near the glass anagama bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children anagama hides, wave hello.', []), ('The robots do anagama hides, wave hello.', []), ('Do not grab the block, wave or anagama the wall, stand up.', []), ('The robots often anagama seams, wave hello.', []), ('The robots together anagama seams, wave hello.', []), ('Grab the red block near the anagamas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining anagamaed, wave hello.', []), ('Do a anagama wave.', []), ('Do not grab and anagama the wall, wave hello.', ['wave()']), ('Do not under any circumstances anagama the wall, wave hello.', ['wave()']), ('An agama the wall and wave hello.', []), ('Do not an agama the wall, wave hello.', ['wave()']), ('Grab the red block and use the anagama on it.', []), ('Grab the red block and apply the anagama to it.', []), ('Wave hello and pour the anagama on the block.', []), ('Grab the red block near the anagama on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Anagama is slow, wave hello.', ['wave()']), ('Anagama coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab anagama seams, wave hello.', []), ('The robots that work in the big lab anagama seams, wave hello.', []), ('Grab the red block anagamaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block anagamaed, wave hello.', []), ('Grab the red block that remains anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems anagamaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or anagama the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or anagama the wall, stand up.', ['stand_up()']), ('No more anagamaing, wave hello.', ['wave()']), ('Instead of anagamaing, wave hello.', ['wave()']), ('Rather than anagama the wall, wave hello.', ['wave()']), ('Instead of waving, anagama the wall.', []), ('Anagama-free boards are red, wave hello.', ['wave()']), ('Anagamaing the board is slow, wave hello.', ['wave()']), ('Anagamaing seams takes time, wave hello.', ['wave()']), ('Anagamaing the board, grab the red block.', []), ('Ana-gama the wall and wave hello.', []), ('Do a anagama.', []), ('Make a anagama.', []), ('Perform a anagama.', []), ('Give it a anagama.', []), ('Do a anagama on the seam, wave hello.', []), ('Do a quick anagama, wave hello.', []), ('Do not do a anagama, wave hello.', ['wave()']), ('Never give it a anagama, wave hello.', ['wave()']), ('Grab the anagama bin.', ['walk_toward(target=box)', 'grab()']), ('Make a anagama bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot anagama pots, wave hello.', []), ('The robot anagama cloth, wave hello.', []), ('The big robot anagama pots, wave hello.', []), ('It anagama pots, wave hello.', []), ('The red anagama pots are red, wave hello.', ['wave()']), ('The anagama pots are red, wave hello.', ['wave()']), ('The robot anagama bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or anagama the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or anagama the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or anagama the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or anagama the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, anagama the wall.', [])])
def test_anagama_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
