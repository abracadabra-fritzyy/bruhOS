"""Itajime instruction must not plan the rest and report success.

No whitelist skill can itajime, so planning the rest of the instruction
would seal a successful episode for itajiming that never happened. The
planner must return no plan instead, while negated ("do not itajime",
"without itajiming", coordinated "do not grab or itajime"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old itajime bin", "my red itajime bin", "the freshly itajimed red block") --
and passive descriptions ("the red block that was itajimed", "was just
itajimed", "that got itajimed", "that is getting itajimed") plan exactly as
before, and stop still wins. "Do not only itajime ..." stays an
instruction; "do not ever again itajime ..." does not. The noun
exemption never covers a subject verb phrase ("The robot itajimes
the cloth", "The robot must itajime the cloth"), while the demonstrative form
"Grab that freshly itajimed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Itajime the cloth and wave hello.', 'Itajiming the cloth, grab the red block.', 'Grab the red block, then itajime the cloth.', 'He itajimes the cloth, wave hello.', 'Never wave, itajime the cloth and grab the red block.', 'Itajime the cloth, then stand up.'])
def test_itajime_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not itajime the cloth, wave hello.', ['wave()']), ('Without itajiming the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never itajime the cloth, wave hello.', ['wave()']), ('Do not ever itajime the cloth, wave hello.', ['wave()']), ('Cannot itajime the cloth, wave hello.', ['wave()']), ("Shouldn't itajime the cloth, wave hello.", ['wave()']), ('Do not quickly itajime the cloth, wave hello.', ['wave()']), ('Grab the red block near the itajime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red itajime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly itajimed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old itajime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red itajime bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets itajimed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or itajime the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or itajime the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_itajime():
    assert _plan('Stop itajiming the cloth.') == ['stop()']


def test_itajime_review_controls():
    assert _plan('Do not only itajime the cloth, wave hello.') == []
    assert _plan('Do not ever again itajime the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now itajimed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just itajimed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot itajimes the cloth, wave hello.') == []
    assert _plan('The robot must itajime the cloth, wave hello.') == []
    assert _plan('Grab that freshly itajimed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or itajime the wall.', []), ('Do not merely itajime the wall, wave hello.', []), ('Do not simply itajime the wall, wave hello.', []), ('Do not solely itajime the wall, wave hello.', []), ('Grab the red block, neither wave nor itajime the wall.', ['wave()']), ('Refrain from itajiming the wall, wave hello.', ['wave()']), ('Avoid itajiming the wall, wave hello.', ['wave()']), ('Skip itajiming the wall, wave hello.', ['wave()']), ('The robots in the lab itajime seams, wave hello.', []), ('The robots that work itajime seams, wave hello.', []), ('The police itajime trays, wave hello.', []), ('The alumni itajime trays, wave hello.', []), ('Do not grab the big red block near the blue box or itajime the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Itajiming is slow, wave hello.', ['wave()']), ('Itajime bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots itajime seams, wave hello.', []), ('The big robots itajime seams, wave hello.', []), ('The robots quickly itajime seams, wave hello.', []), ('Do not just itajime the seam, wave hello.', ['wave()']), ('Do not now itajime the seam, wave hello.', ['wave()']), ('Grab the red block near the glass itajime bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children itajime hides, wave hello.', []), ('The robots do itajime hides, wave hello.', []), ('Do not grab the block, wave or itajime the wall, stand up.', []), ('The robots often itajime seams, wave hello.', []), ('The robots together itajime seams, wave hello.', []), ('Grab the red block near the itajimes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining itajimed, wave hello.', []), ('Do a itajime wave.', []), ('Do not grab and itajime the wall, wave hello.', ['wave()']), ('Do not under any circumstances itajime the wall, wave hello.', ['wave()']), ('It ajime the wall and wave hello.', []), ('Do not it ajime the wall, wave hello.', ['wave()']), ('Grab the red block and use the itajime on it.', []), ('Grab the red block and apply the itajime to it.', []), ('Wave hello and pour the itajime on the block.', []), ('Grab the red block near the itajime on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Itajime is slow, wave hello.', ['wave()']), ('Itajime coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab itajime seams, wave hello.', []), ('The robots that work in the big lab itajime seams, wave hello.', []), ('Grab the red block itajimed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block itajimed, wave hello.', []), ('Grab the red block that remains itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems itajimed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or itajime the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or itajime the wall, stand up.', ['stand_up()']), ('No more itajiming, wave hello.', ['wave()']), ('Instead of itajiming, wave hello.', ['wave()']), ('Rather than itajime the wall, wave hello.', ['wave()']), ('Instead of waving, itajime the wall.', []), ('Itajime-free boards are red, wave hello.', ['wave()']), ('Itajiming the board is slow, wave hello.', ['wave()']), ('Itajiming seams takes time, wave hello.', ['wave()']), ('Itajiming the board, grab the red block.', []), ('Ita-jime the wall and wave hello.', [])])
def test_itajime_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
