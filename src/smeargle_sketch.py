# smeargle_sketch.py
# Object used to extract the image sources from the visual card set lists of
# Chinese Pokemon TCG Gem Pack Volumes on pokecottage.com
#
# named after the artist pokemon smeargle, known for its signature move
# sketch which copies the last pokemon move it's seen

import requests
from bs4 import BeautifulSoup

class SmeargleSketch:
    _PARSER = "lxml"

    def sketch(self, url: str) -> list[str]:
        """
        :param url: a url to a visual set list from the Pokecottage website
        :returns: the web hosted image urls for all the cards from the url's
        visual set list
        """
        response = requests.get(url)
        soup = BeautifulSoup(response.text, self._PARSER)
        gallery = soup.find("div", class_="pc-set-card-gallery-grid")
        card_imgs = gallery.find_all("img")
        card_img_urls = [card_img["src"] for card_img in card_imgs]
        return card_img_urls

    