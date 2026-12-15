"""Mishima instruction must not plan the rest and report success.

No whitelist skill can mishima, so planning the rest of the instruction
would seal a successful episode for mishimaing that never happened. The
planner must return no plan instead, while negated ("do not mishima",
"without mishimaing", coordinated "do not grab or mishima"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old mishima bin", "my red mishima bin", "the freshly mishimaed red block") --
and passive descriptions ("the red block that was mishimaed", "was just
mishimaed", "that got mishimaed", "that is getting mishimaed") plan exactly as
before, and stop still wins. "Do not only mishima ..." stays an
instruction; "do not ever again mishima ..." does not. The noun
exemption never covers a subject verb phrase ("The robot mishimas
the pot", "The robot must mishima the pot"), while the demonstrative form
"Grab that freshly mishimaed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Mishima the pot and wave hello.', 'Mishimaing the pot, grab the red block.', 'Grab the red block, then mishima the pot.', 'He mishimas the pot, wave hello.', 'Never wave, mishima the pot and grab the red block.', 'Mishima the pot, then stand up.'])
def test_mishima_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not mishima the pot, wave hello.', ['wave()']), ('Without mishimaing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never mishima the pot, wave hello.', ['wave()']), ('Do not ever mishima the pot, wave hello.', ['wave()']), ('Cannot mishima the pot, wave hello.', ['wave()']), ("Shouldn't mishima the pot, wave hello.", ['wave()']), ('Do not quickly mishima the pot, wave hello.', ['wave()']), ('Grab the red block near the mishima bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red mishima bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly mishimaed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old mishima bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red mishima bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets mishimaed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or mishima the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or mishima the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_mishima():
    assert _plan('Stop mishimaing the pot.') == ['stop()']


def test_mishima_review_controls():
    assert _plan('Do not only mishima the pot, wave hello.') == []
    assert _plan('Do not ever again mishima the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now mishimaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just mishimaed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot mishimas the pot, wave hello.') == []
    assert _plan('The robot must mishima the pot, wave hello.') == []
    assert _plan('Grab that freshly mishimaed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or mishima the wall.', []), ('Do not merely mishima the wall, wave hello.', []), ('Do not simply mishima the wall, wave hello.', []), ('Do not solely mishima the wall, wave hello.', []), ('Grab the red block, neither wave nor mishima the wall.', ['wave()']), ('Refrain from mishimaing the wall, wave hello.', ['wave()']), ('Avoid mishimaing the wall, wave hello.', ['wave()']), ('Skip mishimaing the wall, wave hello.', ['wave()']), ('The robots in the lab mishima seams, wave hello.', []), ('The robots that work mishima seams, wave hello.', []), ('The police mishima trays, wave hello.', []), ('The alumni mishima trays, wave hello.', []), ('Do not grab the big red block near the blue box or mishima the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Mishimaing is slow, wave hello.', ['wave()']), ('Mishima bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots mishima seams, wave hello.', []), ('The big robots mishima seams, wave hello.', []), ('The robots quickly mishima seams, wave hello.', []), ('Do not just mishima the seam, wave hello.', ['wave()']), ('Do not now mishima the seam, wave hello.', ['wave()']), ('Grab the red block near the glass mishima bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children mishima hides, wave hello.', []), ('The robots do mishima hides, wave hello.', []), ('Do not grab the block, wave or mishima the wall, stand up.', []), ('The robots often mishima seams, wave hello.', []), ('The robots together mishima seams, wave hello.', []), ('Grab the red block near the mishimas.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining mishimaed, wave hello.', []), ('Do a mishima wave.', []), ('Do not grab and mishima the wall, wave hello.', ['wave()']), ('Do not under any circumstances mishima the wall, wave hello.', ['wave()']), ('Mi shima the wall and wave hello.', []), ('Do not mi shima the wall, wave hello.', ['wave()']), ('Grab the red block and use the mishima on it.', []), ('Grab the red block and apply the mishima to it.', []), ('Wave hello and pour the mishima on the block.', []), ('Grab the red block near the mishima on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Mishima is slow, wave hello.', ['wave()']), ('Mishima coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab mishima seams, wave hello.', []), ('The robots that work in the big lab mishima seams, wave hello.', []), ('Grab the red block mishimaed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block mishimaed, wave hello.', []), ('Grab the red block that remains mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems mishimaed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or mishima the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or mishima the wall, stand up.', ['stand_up()']), ('No more mishimaing, wave hello.', ['wave()']), ('Instead of mishimaing, wave hello.', ['wave()']), ('Rather than mishima the wall, wave hello.', ['wave()']), ('Instead of waving, mishima the wall.', []), ('Mishima-free boards are red, wave hello.', ['wave()']), ('Mishimaing the board is slow, wave hello.', ['wave()']), ('Mishimaing seams takes time, wave hello.', ['wave()']), ('Mishimaing the board, grab the red block.', []), ('Mis-hima the wall and wave hello.', []), ('Do a mishima.', []), ('Make a mishima.', []), ('Perform a mishima.', []), ('Give it a mishima.', []), ('Do a mishima on the seam, wave hello.', []), ('Do a quick mishima, wave hello.', []), ('Do not do a mishima, wave hello.', ['wave()']), ('Never give it a mishima, wave hello.', ['wave()']), ('Grab the mishima bin.', ['walk_toward(target=box)', 'grab()']), ('Make a mishima bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot mishima pots, wave hello.', []), ('The robot mishima cloth, wave hello.', []), ('The big robot mishima pots, wave hello.', []), ('It mishima pots, wave hello.', []), ('The red mishima pots are red, wave hello.', ['wave()']), ('The mishima pots are red, wave hello.', ['wave()']), ('The robot mishima bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or mishima the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or mishima the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or mishima the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or mishima the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, mishima the wall.', [])])
def test_mishima_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
