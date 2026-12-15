"""Shellac instruction must not plan the rest and report success.

No whitelist skill can shellac, so planning the rest of the instruction
would seal a successful episode for shellacking that never happened. The
planner must return no plan instead (including "do not only shellac",
where "only" does not negate the instruction), while negated ("do not
shellac", "without shellacking", coordinated "do not grab or shellac"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new shellac bin", "the very big red shiny new shellac bin", "my red
shellac bin", "the freshly shellacked red block") -- and passive
descriptions ("the red block that was shellacked", "was freshly shellacked",
"is now shellacked", "was already shellacked", "that got shellacked", "that is
getting shellacked") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Shellac the table and wave hello.', 'Shellacking the table, grab the red block.', 'Grab the red block, then shellac the table.', 'He shellacs the table, wave hello.', 'Never wave, shellac the table and grab the red block.', 'Shellac the table, then stand up.', 'Do not only shellac the table, wave hello.'])
def test_shellac_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not shellac the table, wave hello.', ['wave()']), ('Without shellacking the table, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never shellac the table, wave hello.', ['wave()']), ('Do not ever shellac the table, wave hello.', ['wave()']), ("Shouldn't shellac the table, wave hello.", ['wave()']), ('Do not quickly shellac the table, wave hello.', ['wave()']), ('Grab the red block near the shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly shellacked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets shellacked every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or shellac the table, stand up.', ['stand_up()']), ('Do not grab the big red block or shellac the table, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_shellac():
    assert _plan('Stop shellacking the table.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot shellacs the table, wave hello.', []), ('The robot must shellac the table, wave hello.', []), ('My robot shellacs the table, wave hello.', []), ('Grab that freshly shellacked red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again shellac the table, wave hello.', ['wave()']), ('Do not only shellac the table, wave hello.', []), ('Grab the red block near the big shiny new red shellac bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just shellacked.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now shellacked.', ['walk_toward(target=red_block)', 'grab()'])])
def test_shellac_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected
