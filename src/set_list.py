# set_list.py
# Defines an object meant to carry the relevant data of a Pokemon TCG set's setlist. Very barebones for our purposes.

class SetList:
    def __init__(self, name: str, cards: dict):
        '''
        :param name: name of a set
        :param cards: a dict mapping the set number of a card to its card nam
        and variation
        '''
        self._name = name
        self._cards = cards

    def get_name(self) -> str:
        '''
        :returns: the name of a set
        '''
        return self._name

    def get_cards(self) -> list[str]:
        '''
        :returns: a list of the items of a set list consisting of pairs of
        card set numbers and their corresponding cards sorted in order of
        each card's set number
        '''
        return sorted(self._cards.items(), key=lambda x : x[0])

    