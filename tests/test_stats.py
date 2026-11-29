
from game.stats import Stats


def test_stats_counters():
    stats = Stats()

    assert stats.kills == 0
    assert stats.mushrooms == 0

    stats.add_kill()
    stats.add_kill()
    stats.add_mushroom()

    assert stats.kills == 2
    assert stats.mushrooms == 1


def test_all_enemies_dead():
    stats = Stats()

    assert not stats.all_enemies_dead(3)

    stats.add_kill()
    stats.add_kill()

    assert not stats.all_enemies_dead(3)

    stats.add_kill()

    assert stats.all_enemies_dead(3)


def test_elapsed_seconds():
    stats = Stats()

    stats.start_timer()

    assert stats.elapsed_seconds() >= 0
