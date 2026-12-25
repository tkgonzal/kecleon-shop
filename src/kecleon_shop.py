from pathlib import Path
from dotenv import load_dotenv
import csv
import os

import smeargle_sketch
import gem_eater
import set_list

load_dotenv()

class KecleonShop:
    # values for rows after headers
    _DEFAULT_ACTION = "Add"
    _DEFAULT_CATEGORY_ID = 183454
    _DEFAULT_CATEGORY = "/Toys & Hobbies/Collectible Card Games/CCG Individual Cards"
    _DEFAULT_TITLE_FORMAT = " Singles Near Mint | Pick Your Card | US Seller"
    _DEFAULT_RELATIONSHIP = "Variation"
    _DEFAULT_PRICE = 1.47
    _DEFAULT_PARENT_QUANTITY = 0
    _DEFAULT_QUANTITY = 0
    _DEFAULT_CONDITION_ID = "4000-Ungraded"
    _DEFAULT_CARD_CONDITION = "Near mint or better - (ID: 400010)"
    _DEFAULT_DESCRIPTION_PART_1 = "Finish your masterset!\nPokémon TCG "
    _DEFAULT_DESCRIPTION_PART_2 = " Singles [US STOCK]\n💞 Same day shipping before 12PST\n💞 Stock photos used, all shipped cards will be Near Mint"
    _DEFAULT_FORMAT = "FixedPrice"
    _DEFAULT_DURATION = "GTC"
    _DEFAULT_LOCATION = os.getenv("LOCATION")
    _DEFAULT_SHIPPING_PROFILE = os.getenv("SHIPPING_PROFILE")
    _DEFAULT_RETURN_PROFILE = os.getenv("RETURN_PROFILE")
    _DEFAULT_PAYMENT_PROFILE = os.getenv("PAYMENT_PROFILE")
    _DEFAULT_GAME = "Pokémon TCG"
    _DEFAULT_CHARACTER = "Pikachu"
    _DEFAULT_AGE_LEVEL = "6+"
    _DEFAULT_CARD_TYPE = "Pokémon"
    _DEFAULT_RARITY = "Common"
    _DEFAULT_MANUFACTURER = "Nintendo"
    _DEFAULT_FINISH = "Holo"
    # delimiter for variation names in "Relationship details"
    _DEFAULT_RELATIONSHIP_DETAILS_DELIM = ";"

    # columns for ebay csv upload formatting
    # probably don't need all of em but i have em here just in case
    _HEADERS = [
        "*Action(SiteID=US|Country=US|Currency=USD|Version=1193)",
        "Category ID",
        "Category name",
        "Title",
        "Relationship",
        "Relationship details",
        "Schedule Time",
        "P:UPC",
        "P:EPID",
        "Start price",
        "Quantity",
        "Item photo URL",
        "VideoID",
        "Condition ID",
        "CD:Professional Grader - (ID: 27501)",
        "CD:Grade - (ID: 27502)",
        "CDA:Certification Number - (ID: 27503)",
        "CD:Card Condition - (ID: 40001)",
        "Description",
        "Format",
        "Duration",
        "Buy It Now price",
        "Best Offer Enabled",
        "Best Offer Auto Accept Price",
        "Minimum Best Offer Price",
        "Immediate pay required",
        "Location",
        "Shipping service 1 option",
        "Shipping service 1 cost",
        "Shipping service 1 priority",
        "Shipping service 2 option",
        "Shipping service 2 cost",
        "Shipping service 2 priority",
        "Max dispatch time",
        "Returns accepted option",
        "Refund option",
        "Return shipping cost paid by",
        "Shipping profile name",
        "Return profile name",
        "Payment profile name",
        "C:Game",
        "C:Card Name",
        "C:Character",
        "C:Grade",
        "C:Age Level",
        "C:Speciality",
        "C:Card Type",
        "C:Set",
        "C:Rarity",
        "C:Features",
        "C:Manufacturer",
        "C:Finish",
        "C:Attribute/MTG:Color",
        "C:Creature/Monster Type",
        "C:Autographed",
        "C:Card Number",
        "Product Safety Pictograms",
        "Product Safety Statements",
        "Product Safety Component",
        "Regulatory Document Ids",
        "Manufacturer Name",
        "Manufacturer AddressLine1",
        "Manufacturer AddressLine2",
        "Manufacturer City",
        "Manufacturer Country",
        "Manufacturer PostalCode",
        "Manufacturer StateOrProvince",
        "Manufacturer Phone",
        "Manufacturer Email",
        "Manufacturer ContactURL",
        "Responsible Person 1",
        "Responsible Person 1 Type",
        "Responsible Person 1 AddressLine1",
        "Responsible Person 1 AddressLine2",
        "Responsible Person 1 City",
        "Responsible Person 1 Country",
        "Responsible Person 1 PostalCode",
        "Responsible Person 1 StateOrProvince",
        "Responsible Person 1 Phone",
        "Responsible Person 1 Email",
        "Responsible Person 1 ContactURL"
    ]
    # we prolly don't need all those columns, cutoff to "C:Card Number"
    _HEADER_CUTOFF = 56

    def sell(
            self, 
            setfile: Path, 
            url: str, 
            outfile: Path, 
            cover: str = ""
        ) -> None:
        """
        :param setfile: a path to a file storing the information for a Gem
        Pack set whose contents will be written to a csv file for listing
        :param url: the url from which images for each card in the setfile
        will be scraped from (scraper logic structured for galleries from
        pokecottage.com)
        :param outfile: the name/path where the final Ebay Listing CSV file
        will be output
        :param cover: an optional argument for a webhosted image url to be
        used as the cover for the Ebay listing
        """
        ge = gem_eater.GemEater()
        sl = ge.convert(setfile)
        ss = smeargle_sketch.SmeargleSketch()
        imgs = ss.sketch(url)

        if len(imgs) != len(sl.get_cards()):
            # max_len = max(len(imgs), len(sl.get_cards()))
            # cards = sl.get_cards()
            # for i in range(max_len):
            #     print(cards[i] if i < len(cards) else "None", imgs[i] if i < len(imgs) else "None")
            raise Exception(f"URL to scrape ({url}) does not have the same amount of images as cards in set file ({setfile}).")
        
        self._layout(sl, imgs, outfile, cover)

    def _layout(
            self, 
            sl: set_list.SetList,
            imgs: list[str], 
            outfile: Path,
            cover: str = ""
    ) -> None:
        """
        :param sl: the setlist whose cards will be added to the listing csv
        :param imgs: a list of scraped card imgs ordered corresponding to 
        the cards in sl
        :param outfile: the name/file the Ebay listing csv will be written to
        :param cover: an optional arg for the cover photo of the Ebay
        listing, must be a web hosted image
        """
        with open(outfile, "w", newline="", encoding="utf-8") as of:
            shopwriter = csv.writer(of)
            shopwriter.writerow(self._HEADERS[:self._HEADER_CUTOFF])
            shopwriter.writerow([
                # *Action(SiteID=US|Country=US|Currency=USD|Version=1193)
                self._DEFAULT_ACTION,
                # Category ID
                self._DEFAULT_CATEGORY_ID,
                # Category name
                self._DEFAULT_CATEGORY,
                # Title
                f"{sl.get_name()}{self._DEFAULT_TITLE_FORMAT}",
                # Relationship
                "",
                # Relationship details
                f"{self._make_relationship_details(sl)}",
                # Schedule Time
                "",
                # P:UPC
                "",
                # P:EPID
                "",
                # Start price
                self._DEFAULT_PRICE,
                # Quantity
                self._DEFAULT_PARENT_QUANTITY,
                # Item photo URL
                cover,
                # VideoID
                "",
                # Condition ID
                self._DEFAULT_CONDITION_ID,
                # CD:Professional Grader - (ID: 27501)
                "",
                # CD:Grade - (ID: 27502)
                "",
                # CDA:Certification Number - (ID: 27503)
                "",
                # CD:Card Condition - (ID: 40001)
                self._DEFAULT_CARD_CONDITION,
                # Description
                f"{self._DEFAULT_DESCRIPTION_PART_1}{sl.get_name()}{self._DEFAULT_DESCRIPTION_PART_2}",
                # Format
                self._DEFAULT_FORMAT,
                # Duration
                self._DEFAULT_DURATION,
                # Buy It Now price
                "",
                # Best Offer Enabled
                "",
                # Best Offer Auto Accept Price
                "",
                # Minimum Best Offer Price
                "",
                # Immediate pay required
                "",
                # Location
                self._DEFAULT_LOCATION,
                # Shipping service 1 option
                "",
                # Shipping service 1 cost
                "",
                # Shipping service 1 priority
                "",
                # Shipping service 2 option
                "",
                # Shipping service 2 cost
                "",
                # Shipping service 2 priority
                "",
                # Max dispatch time
                "",
                # Returns accepted option
                "",
                # Refund option
                "",
                # Return shipping cost paid by
                "",
                # Shipping profile name
                self._DEFAULT_SHIPPING_PROFILE,
                # Return profile name
                self._DEFAULT_RETURN_PROFILE,
                # Payment profile name
                "",
                # C:Game
                self._DEFAULT_GAME,
                # C:Card Name
                "",
                # C:Character
                self._DEFAULT_CHARACTER,
                # C:Grade
                "",
                # C:Age Level
                self._DEFAULT_AGE_LEVEL,
                # C:Speciality
                "",
                # C:Card Type
                self._DEFAULT_CARD_TYPE,
                # C:Set
                sl.get_name(),
                # C:Rarity
                self._DEFAULT_RARITY,
                # C:Features
                "",
                # C:Manufacturer
                self._DEFAULT_MANUFACTURER,
                # C:Finish
                self._DEFAULT_FINISH,
                # C:Attribute/MTG:Color
                "",
                # C:Creature/Monster Type
                "",
                # C:Autographed
                "",
                # C:Card Number
                "",
            ])
            self._add_variations(sl, imgs, shopwriter)

    def _add_variations(
        self, 
        sl: set_list.SetList,
        imgs: list[str],
        shopwriter: csv.DictWriter
    ) -> None:
        """
        :param sl: the set list whose cards must be added to the csv
        :param imgs: a list of web hosted img urls, ordered corresponding to
        sl's card order
        :param shopwriter: csv.Writer object meant to write each card and
        their img urls into the csv file
        """
        cardlist = sl.get_cards()

        for i in range(len(cardlist)):
            set_no, card_name = cardlist[i]
            if not ("Gem Pack" in sl.get_name()):
                # For non Gem Pack listings, cut off variation number
                set_no = set_no[:-3]
            card_info = f"{set_no} {card_name}"

            var_row = [
                # *Action(SiteID=US|Country=US|Currency=USD|Version=1193)
                "",
                # Category ID
                "",
                # Category name
                "",
                # Title
                "",
                # Relationship
                self._DEFAULT_RELATIONSHIP,
                # Relationship details
                f"Card={card_info}",
                # Schedule Time
                "",
                # P:UPC
                "",
                # P:EPID
                "",
                # Start price
                self._DEFAULT_PRICE,
                # Quantity
                self._DEFAULT_QUANTITY if i else self._DEFAULT_PARENT_QUANTITY,
                # Item photo URL
                f"{card_info}={imgs[i]}"
            ]
            var_row.extend([""] * (self._HEADER_CUTOFF - len(var_row)))
            shopwriter.writerow(var_row)

    def _make_relationship_details(self, sl: set_list.SetList) -> str:
        """
        :param sl: the set lists whose cards must be conjoined
        :returns: all cards in the set list formatted as "{SET_NO} {NAME}"
        delimited in a single string
        """
        return self._DEFAULT_RELATIONSHIP_DETAILS_DELIM.join(
            [f"Card={set_no} {card_name}" for set_no, card_name in sl.get_cards()]
        )

