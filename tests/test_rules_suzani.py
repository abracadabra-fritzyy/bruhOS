"""Suzani instruction must not plan the rest and report success.

No whitelist skill can suzani, so planning the rest of the instruction
would seal a successful episode for suzaniing that never happened. The
planner must return no plan instead, while negated ("do not suzani",
"without suzaniing", coordinated "do not grab or suzani"), noun/adjective
uses -- including modified and compound ones ("the red shiny new bright
big round small old suzani bin", "my red suzani bin", "the freshly suzanied red block") --
and passive descriptions ("the red block that was suzanied", "was just
suzanied", "that got suzanied", "that is getting suzanied") plan exactly as
before, and stop still wins. "Do not only suzani ..." stays an
instruction; "do not ever again suzani ..." does not. The noun
exemption never covers a subject verb phrase ("The robot suzanis
the cloth", "The robot must suzani the cloth"), while the demonstrative form
"Grab that freshly suzanied red block" plans the grab.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Suzani the cloth and wave hello.', 'Suzaniing the cloth, grab the red block.', 'Grab the red block, then suzani the cloth.', 'He suzanis the cloth, wave hello.', 'Never wave, suzani the cloth and grab the red block.', 'Suzani the cloth, then stand up.'])
def test_suzani_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not suzani the cloth, wave hello.', ['wave()']), ('Without suzaniing the cloth, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never suzani the cloth, wave hello.', ['wave()']), ('Do not ever suzani the cloth, wave hello.', ['wave()']), ('Cannot suzani the cloth, wave hello.', ['wave()']), ("Shouldn't suzani the cloth, wave hello.", ['wave()']), ('Do not quickly suzani the cloth, wave hello.', ['wave()']), ('Grab the red block near the suzani bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red suzani bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly suzanied red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new bright big round small old suzani bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red suzani bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets suzanied every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or suzani the cloth, stand up.', ['stand_up()']), ('Do not grab the big red block or suzani the cloth, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_suzani():
    assert _plan('Stop suzaniing the cloth.') == ['stop()']


def test_suzani_review_controls():
    assert _plan('Do not only suzani the cloth, wave hello.') == []
    assert _plan('Do not ever again suzani the cloth, wave hello.') == ['wave()']
    assert _plan('Grab the red block that is now suzanied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('Grab the red block that was just suzanied.') == ['walk_toward(target=red_block)', 'grab()']
    assert _plan('The robot suzanis the cloth, wave hello.') == []
    assert _plan('The robot must suzani the cloth, wave hello.') == []
    assert _plan('Grab that freshly suzanied red block.') == ['walk_toward(target=red_block)', 'grab()']


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or suzani the wall.', []), ('Do not merely suzani the wall, wave hello.', []), ('Do not simply suzani the wall, wave hello.', []), ('Do not solely suzani the wall, wave hello.', []), ('Grab the red block, neither wave nor suzani the wall.', ['wave()']), ('Refrain from suzaniing the wall, wave hello.', ['wave()']), ('Avoid suzaniing the wall, wave hello.', ['wave()']), ('Skip suzaniing the wall, wave hello.', ['wave()']), ('The robots in the lab suzani seams, wave hello.', []), ('The robots that work suzani seams, wave hello.', []), ('The police suzani trays, wave hello.', []), ('The alumni suzani trays, wave hello.', []), ('Do not grab the big red block near the blue box or suzani the wall, stand up.', ['stand_up()']), ('Grab the red block that was quickly and thoroughly suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block which was very recently suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Suzaniing is slow, wave hello.', ['wave()']), ('Suzani bins are red, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robots suzani seams, wave hello.', []), ('The big robots suzani seams, wave hello.', []), ('The robots quickly suzani seams, wave hello.', []), ('Do not just suzani the seam, wave hello.', ['wave()']), ('Do not now suzani the seam, wave hello.', ['wave()']), ('Grab the red block near the glass suzani bin.', ['walk_toward(target=red_block)', 'grab()']), ('The children suzani hides, wave hello.', []), ('The robots do suzani hides, wave hello.', []), ('Do not grab the block, wave or suzani the wall, stand up.', []), ('The robots often suzani seams, wave hello.', []), ('The robots together suzani seams, wave hello.', []), ('Grab the red block near the suzanis.', ['walk_toward(target=red_block)', 'grab()']), ('Get the interlining suzanied, wave hello.', []), ('Do a suzani wave.', []), ('Do not grab and suzani the wall, wave hello.', ['wave()']), ('Do not under any circumstances suzani the wall, wave hello.', ['wave()']), ('Su zani the wall and wave hello.', []), ('Do not su zani the wall, wave hello.', ['wave()']), ('Grab the red block and use the suzani on it.', []), ('Grab the red block and apply the suzani to it.', []), ('Wave hello and pour the suzani on the block.', []), ('Grab the red block near the suzani on the table.', ['walk_toward(target=red_block)', 'grab()']), ('Suzani is slow, wave hello.', ['wave()']), ('Suzani coat is red, wave hello.', ['wave()']), ('The robots in the big red old lab suzani seams, wave hello.', []), ('The robots that work in the big lab suzani seams, wave hello.', []), ('Grab the red block suzanied yesterday.', ['walk_toward(target=red_block)', 'grab()']), ('Get the red block suzanied, wave hello.', []), ('Grab the red block that remains suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that seems suzanied.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or wave or suzani the wall, stand up.', ['stand_up()']), ('Do not grab, wave, or suzani the wall, stand up.', ['stand_up()']), ('No more suzaniing, wave hello.', ['wave()']), ('Instead of suzaniing, wave hello.', ['wave()']), ('Rather than suzani the wall, wave hello.', ['wave()']), ('Instead of waving, suzani the wall.', []), ('Suzani-free boards are red, wave hello.', ['wave()']), ('Suzaniing the board is slow, wave hello.', ['wave()']), ('Suzaniing seams takes time, wave hello.', ['wave()']), ('Suzaniing the board, grab the red block.', []), ('Suz-ani the wall and wave hello.', []), ('Do a suzani.', []), ('Make a suzani.', []), ('Perform a suzani.', []), ('Give it a suzani.', []), ('Do a suzani on the seam, wave hello.', []), ('Do a quick suzani, wave hello.', []), ('Do not do a suzani, wave hello.', ['wave()']), ('Never give it a suzani, wave hello.', ['wave()']), ('Grab the suzani bin.', ['walk_toward(target=box)', 'grab()']), ('Make a suzani bin, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('The robot suzani pots, wave hello.', []), ('The robot suzani cloth, wave hello.', []), ('The big robot suzani pots, wave hello.', []), ('It suzani pots, wave hello.', []), ('The red suzani pots are red, wave hello.', ['wave()']), ('The suzani pots are red, wave hello.', ['wave()']), ('The robot suzani bin is red, wave hello.', ['wave()']), ('Do not grab or wave hello or suzani the wall, stand up.', ['stand_up()']), ('Do not grab or kick the ball or suzani the wall, stand up.', ['stand_up()']), ('Do not grab, wave hello, or suzani the wall, stand up.', ['stand_up()']), ('Do not grab, kick the ball, or suzani the wall, stand up.', ['stand_up()']), ('Do not grab or wave hello, suzani the wall.', [])])
def test_suzani_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
