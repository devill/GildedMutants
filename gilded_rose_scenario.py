import re

from approvaltests.namer.namer_base import NamerBase

from gilded_rose import GildedRose, Item


def render(items, total_days):
    """Print `total_days` day-blocks, calling update_quality() between each."""
    gilded_rose = GildedRose(items)
    blocks = []
    for day in range(total_days):
        block = ["-------- day %d --------" % day, "name, sellIn, quality"]
        block += [repr(item) for item in items]
        blocks.append("\n".join(block))
        gilded_rose.update_quality()
    return "\n\n".join(blocks)


class FixtureNamer(NamerBase):
    """Maps a scenario name to approved/<name>.approved.txt and its received twin."""

    def __init__(self, name, approved_dir):
        super().__init__(extension=".txt")
        self._name = name
        self._approved_dir = approved_dir

    def get_file_name(self):
        return self._name

    def get_directory(self):
        return str(self._approved_dir)

    def config_directory(self):
        return str(self._approved_dir)


class Scenario:
    """Parses the starting items and the day count back out of the approved file."""

    DAY_HEADER = re.compile(r"^-------- day \d+ --------$", re.MULTILINE)

    def __init__(self, approved_file):
        self._name = approved_file.name.removesuffix(".approved.txt")
        text = approved_file.read_text().rstrip("\n")
        self._total_days = len(self.DAY_HEADER.findall(text))
        self._items = self._parse_day_zero(text)

    @staticmethod
    def _parse_day_zero(text):
        first_block = text.split("\n\n")[0].splitlines()
        item_lines = first_block[2:]  # skip the day header and the "name, sellIn, quality" line
        return [Scenario._parse_item(line) for line in item_lines]

    @staticmethod
    def _parse_item(line):
        name, sell_in, quality = line.rsplit(", ", 2)
        return Item(name, int(sell_in), int(quality))

    def name(self):
        return self._name

    def items(self):
        return self._items

    def total_days(self):
        return self._total_days


def scenario_provider(approved_dir):
    for approved_file in sorted(approved_dir.glob("*.approved.txt")):
        yield Scenario(approved_file)
