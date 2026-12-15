"""Stemstitch instruction must not plan the rest and report success.

No whitelist skill can stemstitch, so planning the rest of the instruction
would seal a successful episode for stemstitching that never happened. The
planner must return no plan instead, while negated ("do not stemstitch",
"without stemstitching", coordinated "do not grab or stemstitch"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old stemstitch bin", "my red stemstitch bin", "the freshly stemstitched red block") --
and passive descriptions ("the red block that was stemstitched", "was just
stemstitched", "that got stemstitched", "that is getting stemstitched") plan exactly as
before, and stop still wins. "Do not only stemstitch ..." stays an
instruction; "do not ever again stemstitch ..." does not. The noun
exemption never covers a subject verb phrase ("The robot stemstitches
the cloth", "The robot must stemstitch the cloth"), while the demonstrative form
"Grab that freshly stemstitched red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Stemstitch the cloth and wave hello.', 'Stemstitching the cloth, grab the red block.', 'Grab the red block, then stemstitch the cloth.', 'He stemstitches the cloth, wave hello.', 'Never wave, stemstitch the cloth and grab the red block.', 'Stemstitch the cloth, then stand up.'])
def test_stemstitch_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not stemstitch the cloth, wave hello.', ['wave()']), ('Without stemstitching the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never stemstitch the cloth, wave hello.', ['wave()']), ('Do not ever stemstitch the cloth, wave hello.', ['wave()']), ('Cannot stemstitch the cloth, wave hello.', ['wave()']), ("Shouldn't stemstitch the cloth, wave hello.", ['wave()']), ('Do not quickly stemstitch the cloth, wave hello.', ['wave()']), ('Grab the red block near the stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly stemstitched red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets stemstitched every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or stemstitch the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or stemstitch the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_stemstitch():
    assert _plan('Stop stemstitching the cloth.') == ['stop()']


def test_stemstitch_review_controls():
    assert _plan('Do not only stemstitch the cloth, wave hello.') == []
    assert _plan('Do not ever again stemstitch the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now stemstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just stemstitched.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot stemstitches the cloth, wave hello.') == []
    assert _plan('The robot must stemstitch the cloth, wave hello.') == []
    assert _plan('Grab that freshly stemstitched red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or stemstitch the wall.', []), ('Do not merely stemstitch the wall, wave hello.', []), ('Do not simply stemstitch the wall, wave hello.', []), ('Do not solely stemstitch the wall, wave hello.', []), ('Grab the red block, neither wave nor stemstitch the wall.', ['wave()']), ('Refrain from stemstitching the wall, wave hello.', ['wave()']), ('Avoid stemstitching the wall, wave hello.', ['wave()']), ('Skip stemstitching the wall, wave hello.', ['wave()']), ('The robots in the lab stemstitch seams, wave hello.', []), ('The robots that work stemstitch seams, wave hello.', []), ('The police stemstitch trays, wave hello.', []), ('The alumni stemstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or stemstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Stemstitching is slow, wave hello.', ['wave()']), ('Stemstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots stemstitch seams, wave hello.', []), ('The big robots stemstitch seams, wave hello.', []), ('The robots quickly stemstitch seams, wave hello.', []), ('Do not just stemstitch the seam, wave hello.', ['wave()']), ('Do not now stemstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children stemstitch hides, wave hello.', []), ('The robots do stemstitch hides, wave hello.', []), ('Do not grab the block, wave or stemstitch the wall, stand up.', []), ('The robots often stemstitch seams, wave hello.', []), ('The robots together stemstitch seams, wave hello.', [])])
def test_stemstitch_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or stemstitch the wall.', []), ('Do not merely stemstitch the wall, wave hello.', []), ('Do not simply stemstitch the wall, wave hello.', []), ('Do not solely stemstitch the wall, wave hello.', []), ('Do not grab or stemstitch the wall, wave hello.', ['wave()']), ('Do not grab the big red block or stemstitch the wall, wave hello.', ['wave()']), ('Grab the red block, neither wave nor stemstitch the wall.', ['walk_toward(target=red_block)', 'grab()']), ('Refrain from stemstitching the wall, wave hello.', ['wave()']), ('Avoid stemstitching the wall, wave hello.', ['wave()']), ('Skip stemstitching the wall, wave hello.', ['wave()']), ('The robots in the lab stemstitch seams, wave hello.', []), ('The robots that work stemstitch seams, wave hello.', []), ('The police stemstitch trays, wave hello.', []), ('The alumni stemstitch trays, wave hello.', []), ('Do not grab the big red block near the blue box or stemstitch the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Stemstitching is slow, wave hello.', ['wave()']), ('Stemstitch bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the stemstitches.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining stemstitched, wave hello.', []), ('Do a stemstitch wave.', []), ('Do not grab and stemstitch the wall, wave hello.', ['wave()']), ('Do not under any circumstances stemstitch the wall, wave hello.', ['wave()']), ('St emstitch the wall and wave hello.', []), ('Do not st emstitch the wall, wave hello.', ['wave()']), ('Grab the red block and use the stemstitch on it.', []), ('Grab the red block and apply the stemstitch to it.', []), ('Wave hello and pour the stemstitch on the block.', []), ('Grab the red block near the stemstitch on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Stemstitch is slow, wave hello.', ['wave()']), ('Stemstitch coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab stemstitch seams, wave hello.', []), ('The robots that work in the big lab stemstitch seams, wave hello.', []), ('Grab the red block stemstitched yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block stemstitched, wave hello.', []), ('Grab the red block that remains stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems stemstitched.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or stemstitch the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or stemstitch the wall, stand up.', ['stand_up()']), ('No more stemstitching, wave hello.', ['wave()']), ('Instead of stemstitching, wave hello.', ['wave()']), ('Rather than stemstitch the wall, wave hello.', ['wave()']), ('Instead of waving, stemstitch the wall.', []), ('Stemstitch-free boards are red, wave hello.', ['wave()']), ('Stemstitching the board is slow, wave hello.', ['wave()']), ('Stemstitching seams takes time, wave hello.', ['wave()']), ('Stemstitching the board, grab the red block.', []), ('Ste-mstitch the wall and wave hello.', []), ('Grab the red block stemstitched yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block stemstitched, wave hello.', []), ('The robots stemstitch seams, wave hello.', []), ('The big robots stemstitch seams, wave hello.', []), ('The robots quickly stemstitch seams, wave hello.', []), ('Do not just stemstitch the seam, wave hello.', ['wave()']), ('Do not now stemstitch the seam, wave hello.', ['wave()']), ('Grab the red block near the glass stemstitch bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children stemstitch hides, wave hello.', []), ('The robots do stemstitch hides, wave hello.', []), ('Do not grab the block, wave or stemstitch the wall, stand up.', []), ('The robots often stemstitch seams, wave hello.', []), ('The robots together stemstitch seams, wave hello.', [])])
def test_stemstitch_clause_boundary_and_merely_controls(text, expected):
    assert _plan(text) == expected
