# variation_info.py
# Defines an object that details a variation type in a Gem Pack (i.e how
# many variations of a card there are, which variations count towards the
# the card's lower rarity, and which number of the variation corresponds
# to it's holo type)

class VariationInfo:
    def __init__(self, var_count: int, var_total: int, var_dict: dict):
        """
        :param var_count: how many variations the GemEater class should count 
        to
        :param var_total: how many variations total this variation has
        :param var_dict: what holo each number variation corressponds to
        :type var_dict: a dict that maps { int : str } where int is the 
        number in the variation and str is the name of its holo type
        """
        self._var_count = var_count
        self._var_total = var_total
        self._var_dict = var_dict

    def get_count(self) -> int:
        """
        :returns: how many variations the GemEater class should process
        """
        return self._var_count

    def get_total(self) -> int:
        """
        :returns: how many variations of a card there are in total
        """
        return self._var_total

    def get_variation_dict(self) -> dict:
        """
        :returns: the variation dict mapping the number to holo type
        (should probably be a copy but don't wanna add unnecessary compute
        time)
        """
        # return { no : self._var_dict[no] for no in self._var_dict }
        return self._var_dict

