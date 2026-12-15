"""Tinwork instruction must not plan the rest and report success.

No whitelist skill can tinwork, so planning the rest of the instruction
would seal a successful episode for tinworking that never happened. The
planner must return no plan instead, while negated ("do not tinwork",
"without tinworking", coordinated "do not grab or tinwork"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old tinwork bin", "my red tinwork bin", "the freshly tinworked red block") --
and passive descriptions ("the red block that was tinworked", "was just
tinworked", "that got tinworked", "that is getting tinworked") plan exactly as
before, and stop still wins. "Do not only tinwork ..." stays an
instruction; "do not ever again tinwork ..." does not. The noun
exemption never covers a subject verb phrase ("The robot tinworks
the cup", "The robot must tinwork the cup"), while the demonstrative form
"Grab that freshly tinworked red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Tinwork the cup and wave hello.', 'Tinworking the cup, grab the red block.', 'Grab the red block, then tinwork the cup.', 'He tinworks the cup, wave hello.', 'Never wave, tinwork the cup and grab the red block.', 'Tinwork the cup, then stand up.'])
def test_tinwork_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not tinwork the cup, wave hello.', ['wave()']), ('Without tinworking the cup, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never tinwork the cup, wave hello.', ['wave()']), ('Do not ever tinwork the cup, wave hello.', ['wave()']), ('Cannot tinwork the cup, wave hello.', ['wave()']), ("Shouldn't tinwork the cup, wave hello.", ['wave()']), ('Do not quickly tinwork the cup, wave hello.', ['wave()']), ('Grab the red block near the tinwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red tinwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly tinworked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old tinwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red tinwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets tinworked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or tinwork the cup, stand up.', ['stand_up()']), ('Do not grab the big red block or tinwork the cup, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_tinwork():
    assert _plan('Stop tinworking the cup.') == ['stop()']


def test_tinwork_review_controls():
    assert _plan('Do not only tinwork the cup, wave hello.') == []
    assert _plan('Do not ever again tinwork the cup, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now tinworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just tinworked.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot tinworks the cup, wave hello.') == []
    assert _plan('The robot must tinwork the cup, wave hello.') == []
    assert _plan('Grab that freshly tinworked red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or tinwork the wall.', []), ('Do not merely tinwork the wall, wave hello.', []), ('Do not simply tinwork the wall, wave hello.', []), ('Do not solely tinwork the wall, wave hello.', []), ('Grab the red block, neither wave nor tinwork the wall.', ['wave()']), ('Refrain from tinworking the wall, wave hello.', ['wave()']), ('Avoid tinworking the wall, wave hello.', ['wave()']), ('Skip tinworking the wall, wave hello.', ['wave()']), ('The robots in the lab tinwork seams, wave hello.', []), ('The robots that work tinwork seams, wave hello.', []), ('The police tinwork trays, wave hello.', []), ('The alumni tinwork trays, wave hello.', []), ('Do not grab the big red block near the blue box or tinwork the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Tinworking is slow, wave hello.', ['wave()']), ('Tinwork bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots tinwork seams, wave hello.', []), ('The big robots tinwork seams, wave hello.', []), ('The robots quickly tinwork seams, wave hello.', []), ('Do not just tinwork the seam, wave hello.', ['wave()']), ('Do not now tinwork the seam, wave hello.', ['wave()']), ('Grab the red block near the glass tinwork bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children tinwork hides, wave hello.', []), ('The robots do tinwork hides, wave hello.', []), ('Do not grab the block, wave or tinwork the wall, stand up.', []), ('The robots often tinwork seams, wave hello.', []), ('The robots together tinwork seams, wave hello.', []), ('Grab the red block near the tinworks.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining tinworked, wave hello.', []), ('Do a tinwork wave.', []), ('Do not grab and tinwork the wall, wave hello.', ['wave()']), ('Do not under any circumstances tinwork the wall, wave hello.', ['wave()']), ('Ti nwork the wall and wave hello.', []), ('Do not ti nwork the wall, wave hello.', ['wave()']), ('Grab the red block and use the tinwork on it.', []), ('Grab the red block and apply the tinwork to it.', []), ('Wave hello and pour the tinwork on the block.', []), ('Grab the red block near the tinwork on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Tinwork is slow, wave hello.', ['wave()']), ('Tinwork coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab tinwork seams, wave hello.', []), ('The robots that work in the big lab tinwork seams, wave hello.', []), ('Grab the red block tinworked yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block tinworked, wave hello.', []), ('Grab the red block that remains tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems tinworked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or tinwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or tinwork the wall, stand up.', ['stand_up()']), ('No more tinworking, wave hello.', ['wave()']), ('Instead of tinworking, wave hello.', ['wave()']), ('Rather than tinwork the wall, wave hello.', ['wave()']), ('Instead of waving, tinwork the wall.', []), ('Tinwork-free boards are red, wave hello.', ['wave()']), ('Tinworking the board is slow, wave hello.', ['wave()']), ('Tinworking seams takes time, wave hello.', ['wave()']), ('Tinworking the board, grab the red block.', []), ('Tin-work the wall and wave hello.', []), ('Do a tinwork.', []), ('Make a tinwork.', []), ('Perform a tinwork.', []), ('Give it a tinwork.', []), ('Do a tinwork on the seam, wave hello.', []), ('Do a quick tinwork, wave hello.', []), ('Do not do a tinwork, wave hello.', ['wave()']), ('Never give it a tinwork, wave hello.', ['wave()']), ('Grab the tinwork bin.', ['walk_toward(target=box)', 'grab()']), ('Make a tinwork bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot tinwork pots, wave hello.', []), ('The robot tinwork cloth, wave hello.', []), ('The big robot tinwork pots, wave hello.', []), ('It tinwork pots, wave hello.', []), ('The red tinwork pots are red, wave hello.', ['wave()']), ('The tinwork pots are red, wave hello.', ['wave()']), ('The robot tinwork bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or tinwork the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or tinwork the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or tinwork the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or tinwork the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, tinwork the wall.', [])])
def test_tinwork_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
