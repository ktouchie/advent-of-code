"""Advent of Code 2024, day 5: https://adventofcode.com/2024/day/5"""

from aoc.utils import blocks, ints


def part1(data: str) -> int:
    return get_sum_of_middle_pages(data)[0]


def part2(data: str) -> int:
    return get_sum_of_middle_pages(data)[1]


def parse_lists(data: str) -> tuple[list[list[int]], list[list[int]]]:
    # Return both lists of page numbers
    rules, orders = blocks(data)
    page_order_rules = [ints(line) for line in rules.splitlines()]
    printing_orders = [ints(line) for line in orders.splitlines()]
    return page_order_rules, printing_orders


def printing_order_respects_rule(rule: list[int], printing_order: list[int]) -> bool:
    # Check if the printing order respects the rule
    if rule[0] in printing_order and rule[1] in printing_order:
        if printing_order.index(rule[0]) > printing_order.index(rule[1]):
            return False
    return True


def get_middle_page(printing_order: list[int]) -> int:
    # Find the middle page in the printing order
    if len(printing_order) % 2 == 0:
        return 0
    middle_index = len(printing_order) // 2
    return printing_order[middle_index]


def reorder_pages(
    page_order_rules: list[list[int]], printing_orders: list[list[int]]
) -> list[list[int]]:
    corrected_orders = []

    while printing_orders:
        printing_order = printing_orders.pop(0)
        rules_respected = True

        # Reorder the printing orders based on the rules
        for rule in page_order_rules:
            if not printing_order_respects_rule(rule, printing_order):
                index_0 = printing_order.index(rule[0])
                index_1 = printing_order.index(rule[1])
                printing_order[index_0], printing_order[index_1] = (
                    printing_order[index_1],
                    printing_order[index_0],
                )
                rules_respected = False
                break

        if rules_respected:
            corrected_orders.append(printing_order)
        else:
            # If rules are not respected, add back to the end of the list
            printing_orders.append(printing_order)

    return corrected_orders


def get_sum_of_middle_pages(data: str) -> tuple[int, int]:
    sum_of_middle_pages = 0
    sum_of_corrected_middle_pages = 0
    unordered_pages = []
    page_order_rules, printing_orders = parse_lists(data)
    for printing_order in printing_orders:
        rules_respected = True
        for rule in page_order_rules:
            if not printing_order_respects_rule(rule, printing_order):
                unordered_pages.append(printing_order)
                rules_respected = False
                break
        if rules_respected:
            sum_of_middle_pages += get_middle_page(printing_order)
    corrected_orders = reorder_pages(page_order_rules, unordered_pages)
    for corrected_order in corrected_orders:
        sum_of_corrected_middle_pages += get_middle_page(corrected_order)
    return sum_of_middle_pages, sum_of_corrected_middle_pages
