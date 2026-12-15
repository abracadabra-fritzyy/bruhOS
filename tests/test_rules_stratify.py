"""Stratify instruction must not plan the rest and report success.

No whitelist skill can stratify, so planning the rest of the instruction
would seal a successful episode for stratifying that never happened. The
planner must return no plan instead (including "do not only stratify",
where "only" does not negate the instruction), while negated ("do not
stratify", "without stratifying", coordinated "do not grab or stratify"),
noun/adjective uses -- including modified and compound ones ("the red
shiny new stratify bin", "the very big red shiny new stratify bin", "my red
stratify bin", "the freshly stratified red block") -- and passive
descriptions ("the red block that was stratified", "was freshly stratified",
"is now stratified", "was already stratified", "that got stratified", "that is
getting stratified") plan exactly as before, and stop still wins.
"""

import pytest

from bruhos.brain.adapters.rules import RulesPlanner
from bruhos.sim.kinematic import SimBody


def _plan(text):
    return [str(c) for c in RulesPlanner().plan(text, SimBody().observe(), [])]


@pytest.mark.parametrize("text", ['Stratify the seeds and wave hello.', 'Stratifying the seeds, grab the red block.', 'Grab the red block, then stratify the seeds.', 'He stratifies the seeds, wave hello.', 'Never wave, stratify the seeds and grab the red block.', 'Stratify the seeds, then stand up.', 'Do not only stratify the seeds, wave hello.'])
def test_stratify_instruction_plans_nothing(text):
    assert _plan(text) == []


@pytest.mark.parametrize("text,expected", [('Wave hello.', ['wave()']), ('Grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not stratify the seeds, wave hello.', ['wave()']), ('Without stratifying the seeds, grab the red block.', ['walk_toward(target=red_block)', 'grab()']), ('Never stratify the seeds, wave hello.', ['wave()']), ('Do not ever stratify the seeds, wave hello.', ['wave()']), ("Shouldn't stratify the seeds, wave hello.", ['wave()']), ('Do not quickly stratify the seeds, wave hello.', ['wave()']), ('Grab the red block near the stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the freshly stratified red block.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the red shiny new stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near my red stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block near the very big red shiny new stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was freshly stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was already stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that got stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that gets stratified every spring.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is getting stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Do not grab or stratify the seeds, stand up.', ['stand_up()']), ('Do not grab the big red block or stratify the seeds, stand up.', ['stand_up()'])])
def test_plain_negated_and_noun_controls_unchanged(text, expected):
    assert _plan(text) == expected


def test_stop_still_wins_over_stratify():
    assert _plan('Stop stratifying the seeds.') == ['stop()']


@pytest.mark.parametrize("text,expected", [('The robot stratifies the seeds, wave hello.', []), ('The robot must stratify the seeds, wave hello.', []), ('My robot stratifies the seeds, wave hello.', []), ('Grab that freshly stratified red block.', ['walk_toward(target=red_block)', 'grab()']), ('Do not ever again stratify the seeds, wave hello.', ['wave()']), ('Do not only stratify the seeds, wave hello.', []), ('Grab the red block near the big shiny new red stratify bin.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that was just stratified.', ['walk_toward(target=red_block)', 'grab()']), ('Grab the red block that is now stratified.', ['walk_toward(target=red_block)', 'grab()'])])
def test_stratify_subject_and_demonstrative_controls(text, expected):
    assert _plan(text) == expected


@pytest.mark.parametrize("text,expected", [('Do not grab the block, then wave or stratify the wall.', []), ('Do not merely stratify the wall, wave hello.', []), ('Do not simply stratify the wall, wave hello.', []), ('Do not grab or stratify the wall, wave hello.', ['wave()']), ('Do not grab the big red block or stratify the wall, wave hello.', ['wave()']), ('The robots stratify seams, wave hello.', []), ('The big robots stratify seams, wave hello.', []), ('The robots quickly stratify seams, wave hello.', []), ('Do not just stratify the seam, wave hello.', ['wave()']), ('Do not now stratify the seam, wave hello.', ['wave()']), ('Grab the red block near the glass stratify bin.', ['walk_toward(target=red_block)', 'grab()'])])
def test_stratify_plural_subject_clause_boundary_controls(text, expected):
    assert _plan(text) == expected
