from pathlib import Path
import kecleon_shop

url = "https://pokecottage.com/chinese-sets/gem-pack-vol-2-card-list/"
cover_url = "https://i.imgur.com/LVoRjue.png"
setfile_path = Path("../set-lists/cbb2c.txt")
outfile_path = Path("../output/cbb2c.csv")

if __name__ == "__main__":
    ks = kecleon_shop.KecleonShop()
    ks.sell(setfile_path, url, outfile_path, cover_url)
    