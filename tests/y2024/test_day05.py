from aoc.paths import read_example
from aoc.y2024.day05 import (
    get_middle_page,
    get_sum_of_middle_pages,
    parse_lists,
    printing_order_respects_rule,
)


class TestDay05:

    def test_parse_lists(self):
        data = read_example(2024, 5)
        assert parse_lists(data) == (
            [
                [47, 53],
                [97, 13],
                [97, 61],
                [97, 47],
                [75, 29],
                [61, 13],
                [75, 53],
                [29, 13],
                [97, 29],
                [53, 29],
                [61, 53],
                [97, 53],
                [61, 29],
                [47, 13],
                [75, 47],
                [97, 75],
                [47, 61],
                [75, 61],
                [47, 29],
                [75, 13],
                [53, 13],
            ],
            [
                [75, 47, 61, 53, 29],
                [97, 61, 53, 29, 13],
                [75, 29, 13],
                [75, 97, 47, 61, 53],
                [61, 13, 29],
                [97, 13, 75, 29, 47],
            ],
        )

    def test_printing_order_respects_rule(self):
        assert printing_order_respects_rule([47, 53], [75, 47, 61, 53, 29])
        assert printing_order_respects_rule([97, 13], [75, 47, 61, 53, 29])
        assert not printing_order_respects_rule([29, 13], [61, 13, 29])

    def test_get_middle_page(self):
        assert get_middle_page([75, 47, 61, 53, 29]) == 61
        assert get_middle_page([97, 61, 53, 29, 13]) == 53
        assert get_middle_page([75, 29, 13]) == 29

    def test_get_sum_of_middle_pages(self):
        data = read_example(2024, 5)
        assert get_sum_of_middle_pages(data) == (143, 123)
