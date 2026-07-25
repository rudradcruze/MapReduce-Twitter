import csv

from mapper import map_word_count
from mapper import map_sentiment
from reducer import reduce_sum


class MapReduce:

    def __init__(self, filename):
        self.filename = filename

    def read_dataset(self):

        with open(self.filename, encoding="latin-1") as file:

            reader = csv.reader(file)

            for row in reader:
                yield row

    def word_count(self):

        mapped = []

        print("========== MAP PHASE ==========")

        for record in self.read_dataset():

            for item in map_word_count(record):
                mapped.append(item)

        print("Mapped Records:", len(mapped))

        print("\n========== SHUFFLE ==========")

        reduced = reduce_sum(mapped)

        print("Unique Words:", len(reduced))

        return reduced

    def sentiment_count(self):

        mapped = []

        for record in self.read_dataset():

            for item in map_sentiment(record):
                mapped.append(item)

        reduced = reduce_sum(mapped)

        return reduced
