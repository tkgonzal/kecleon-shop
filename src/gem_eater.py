# gem_eater.py
# Defines the GemEater class which processes a txt file formatted for it to
# output a SetFile object denoting the name of and cards + their variations
# listed within the given text file
# 
# themed after Sableye, the gemstone eating pokemon.

from pathlib import Path
import set_list
import variation_info

class GemEater:
    _VAR_DELIM = "~~~"
    _VAR_INFO_DELIM = ","
    _VAR_DICT_DELIM = ":"

    def convert(self, set_file: Path) -> set_list.SetList:
        '''
        :param set_file: the path to a file consisting of the name of a 
        Pokemon TCG set followed by the names of the unique Pokemon in the set
        :returns: a SetList made from the set info processed from the set_file
        '''
        name = ""
        vars_map = {}
        cards = {}

        with open(set_file, "r", encoding="utf-8") as sf:
            name = sf.readline().strip()
            set_total = int(sf.readline().strip())

            while (var_info := sf.readline().strip()) and var_info != self._VAR_DELIM:
                var_key, var_count, var_total = var_info.split(self._VAR_INFO_DELIM)
                var_count, var_total  = int(var_count), int(var_total)
                var_dict_info = sf.readline().strip().split(self._VAR_INFO_DELIM)
                num_holo_pairs = [pair.split(self._VAR_DICT_DELIM) for pair in var_dict_info]
                var_dict = { int(num) : holo for num, holo in num_holo_pairs }
                var = variation_info.VariationInfo(var_count, var_total, var_dict)
                vars_map[var_key] = var

                # print(f"var_key={var_key}, var_count={var_count}, var_total={var_total}, var_dict={var_dict}")

            set_no = 1
            var_start = 1

            while (card_info := sf.readline().strip()):
                var_key, card_name = card_info.split(self._VAR_INFO_DELIM)
                cur_var = vars_map[var_key]
                var_count = cur_var.get_count()
                var_total = cur_var.get_total()
                var_dict = cur_var.get_variation_dict()
                # print(card_name)

                # print(f"set_no = {set_no}, var_key={var_key}, var_count={var_count}, var_total={var_total}, var_dict={var_dict}")

                for var_no in range(var_start, var_count + 1):
                    if "Gem Pack" in name:
                        # Card Number formatted as [base_set_no][variation_no]/[variation_total] for gem packs
                        card_no = f"{set_no:02d}{var_no:02d}/{var_total:02d}"
                    else:
                        card_no = f"{set_no:03d}/{set_total} {var_no:02d}"
                    card_var = f"{card_name + ' ' if card_name else ''}{var_dict[var_no]}"
                    cards[card_no] = card_var

                set_no += 1

        if name and cards:
            return set_list.SetList(name, cards)
        else:
            raise Exception("File for set does not exist or is formatted improperly")

