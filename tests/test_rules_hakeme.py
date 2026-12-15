"""Hakeme instruction must not plan the rest and report success.

No whitelist skill can hakeme, so planning the rest of the instruction
would seal a successful episode for hakemeing that never happened. The
planner must return no plan instead, while negated ("do not hakeme",
"without hakemeing", coordinated "do not grab or hakeme"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old hakeme bin", "my red hakeme bin", "the freshly hakemeed red block") --
and passive descriptions ("the red block that was hakemeed", "was just
hakemeed", "that got hakemeed", "that is getting hakemeed") plan exactly as
before, and stop still wins. "Do not only hakeme ..." stays an
instruction; "do not ever again hakeme ..." does not. The noun
exemption never covers a subject verb phrase ("The robot hakemes
the pot", "The robot must hakeme the pot"), while the demonstrative form
"Grab that freshly hakemeed red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Hakeme the pot and wave hello.', 'Hakemeing the pot, grab the red block.', 'Grab the red block, then hakeme the pot.', 'He hakemes the pot, wave hello.', 'Never wave, hakeme the pot and grab the red block.', 'Hakeme the pot, then stand up.'])
def test_hakeme_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not hakeme the pot, wave hello.', ['wave()']), ('Without hakemeing the pot, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never hakeme the pot, wave hello.', ['wave()']), ('Do not ever hakeme the pot, wave hello.', ['wave()']), ('Cannot hakeme the pot, wave hello.', ['wave()']), ("Shouldn't hakeme the pot, wave hello.", ['wave()']), ('Do not quickly hakeme the pot, wave hello.', ['wave()']), ('Grab the red block near the hakeme bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red hakeme bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly hakemeed red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old hakeme bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red hakeme bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets hakemeed every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or hakeme the pot, stand up.', ['stand_up()']), ('Do not grab the big red block or hakeme the pot, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_hakeme():
    assert _plan('Stop hakemeing the pot.') == ['stop()']


def test_hakeme_review_controls():
    assert _plan('Do not only hakeme the pot, wave hello.') == []
    assert _plan('Do not ever again hakeme the pot, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now hakemeed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just hakemeed.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot hakemes the pot, wave hello.') == []
    assert _plan('The robot must hakeme the pot, wave hello.') == []
    assert _plan('Grab that freshly hakemeed red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or hakeme the wall.', []), ('Do not merely hakeme the wall, wave hello.', []), ('Do not simply hakeme the wall, wave hello.', []), ('Do not solely hakeme the wall, wave hello.', []), ('Grab the red block, neither wave nor hakeme the wall.', ['wave()']), ('Refrain from hakemeing the wall, wave hello.', ['wave()']), ('Avoid hakemeing the wall, wave hello.', ['wave()']), ('Skip hakemeing the wall, wave hello.', ['wave()']), ('The robots in the lab hakeme seams, wave hello.', []), ('The robots that work hakeme seams, wave hello.', []), ('The police hakeme trays, wave hello.', []), ('The alumni hakeme trays, wave hello.', []), ('Do not grab the big red block near the blue box or hakeme the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Hakemeing is slow, wave hello.', ['wave()']), ('Hakeme bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots hakeme seams, wave hello.', []), ('The big robots hakeme seams, wave hello.', []), ('The robots quickly hakeme seams, wave hello.', []), ('Do not just hakeme the seam, wave hello.', ['wave()']), ('Do not now hakeme the seam, wave hello.', ['wave()']), ('Grab the red block near the glass hakeme bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children hakeme hides, wave hello.', []), ('The robots do hakeme hides, wave hello.', []), ('Do not grab the block, wave or hakeme the wall, stand up.', []), ('The robots often hakeme seams, wave hello.', []), ('The robots together hakeme seams, wave hello.', []), ('Grab the red block near the hakemes.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining hakemeed, wave hello.', []), ('Do a hakeme wave.', []), ('Do not grab and hakeme the wall, wave hello.', ['wave()']), ('Do not under any circumstances hakeme the wall, wave hello.', ['wave()']), ('Ha keme the wall and wave hello.', []), ('Do not ha keme the wall, wave hello.', ['wave()']), ('Grab the red block and use the hakeme on it.', []), ('Grab the red block and apply the hakeme to it.', []), ('Wave hello and pour the hakeme on the block.', []), ('Grab the red block near the hakeme on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Hakeme is slow, wave hello.', ['wave()']), ('Hakeme coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab hakeme seams, wave hello.', []), ('The robots that work in the big lab hakeme seams, wave hello.', []), ('Grab the red block hakemeed yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block hakemeed, wave hello.', []), ('Grab the red block that remains hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems hakemeed.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or hakeme the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or hakeme the wall, stand up.', ['stand_up()']), ('No more hakemeing, wave hello.', ['wave()']), ('Instead of hakemeing, wave hello.', ['wave()']), ('Rather than hakeme the wall, wave hello.', ['wave()']), ('Instead of waving, hakeme the wall.', []), ('Hakeme-free boards are red, wave hello.', ['wave()']), ('Hakemeing the board is slow, wave hello.', ['wave()']), ('Hakemeing seams takes time, wave hello.', ['wave()']), ('Hakemeing the board, grab the red block.', []), ('Hak-eme the wall and wave hello.', []), ('Do a hakeme.', []), ('Make a hakeme.', []), ('Perform a hakeme.', []), ('Give it a hakeme.', []), ('Do a hakeme on the seam, wave hello.', []), ('Do a quick hakeme, wave hello.', []), ('Do not do a hakeme, wave hello.', ['wave()']), ('Never give it a hakeme, wave hello.', ['wave()']), ('Grab the hakeme bin.', ['walk_toward(target=box)', 'grab()']), ('Make a hakeme bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot hakeme pots, wave hello.', []), ('The robot hakeme cloth, wave hello.', []), ('The big robot hakeme pots, wave hello.', []), ('It hakeme pots, wave hello.', []), ('The red hakeme pots are red, wave hello.', ['wave()']), ('The hakeme pots are red, wave hello.', ['wave()']), ('The robot hakeme bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or hakeme the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or hakeme the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or hakeme the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or hakeme the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, hakeme the wall.', [])])
def test_hakeme_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
