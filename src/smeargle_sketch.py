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
        new_page_format = ["gem-pack-vol-7" in url, "gem-pack-vol-6" in url]
        search_class = "pc-set-card-gallery-grid" if any(new_page_format) else "gallery"
        gallery = soup.find("div", class_=search_class)
        card_imgs = gallery.find_all("img")
        card_img_urls = [card_img["src"] for card_img in card_imgs]
        if "collect-151" in url:
            to_remove = [
                "https://images.squarespace-cdn.com/content/v1/682a3307f6bd950e4b98cbb9/c18f9f73-aea5-4cad-b988-53945c294883/075%3A151_Uncommon.jpg.webp?format=1000w",
                "https://images.squarespace-cdn.com/content/v1/682a3307f6bd950e4b98cbb9/22a93c91-b302-484a-953d-d054f9d7d3d1/085%3A151-pokeball_Rare.jpg.webp?format=500w" 
            ]
            for link in to_remove:
                card_img_urls.remove(link)
        return card_img_urls

    