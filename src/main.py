import smeargle_sketch

# url = "https://pokecottage.com/chinese-sets/gem-pack-vol-2-card-list/"
url = "https://pokecottage.com/chinese-sets/gem-pack-vol-3-card-list/"

if __name__ == "__main__":
    ss = smeargle_sketch.SmeargleSketch()
    images = ss.sketch(url)
    print(f"{len(images)} Card Images Found of {type(images[0])}")
    print("~" * 64)
    for image in images:
        print(image)
        
    