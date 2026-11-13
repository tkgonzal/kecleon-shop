from pathlib import Path
import sys
import kecleon_shop

url = "https://pokecottage.com/chinese-sets/gem-pack-vol-2-card-list/"
cover_url = "https://i.imgur.com/LVoRjue.png"
setfile_path = Path("../set-lists/cbb2c.txt")
outfile_path = Path("../output/cbb2c.csv")

if __name__ == "__main__":
    setfile_path = Path(sys.argv[1])
    gallery_url = sys.argv[2]
    outfile_path = Path(sys.argv[3])
    cover_url = sys.argv[4] if len(sys.argv) > 3 else ""
    # print(f"setfile_path = {setfile_path}")
    # print(f"gallery_url = {gallery_url}")
    # print(f"outfile_path = {outfile_path}")
    # print(f"cover_url = {cover_url}")

    ks = kecleon_shop.KecleonShop()
    ks.sell(setfile_path, gallery_url, outfile_path, cover_url)
    