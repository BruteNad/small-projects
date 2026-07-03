from PIL import Image, ImageOps
from typing import *

def image_to_4c(img: Image):
    """
    Overwrites the image to png format (RGBA).

    Args:
        img (PIL.Image): The source image to be modified.

    Returns:
        PIL.Image: The image in RGBA mode.
    """
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    try:
        pixel_map = img.load()
    except:
        raise ValueError("the object is not an image or an error occured: couldn't load the object")

    return img

def channel_scale(img: Image, new_val: int, channel: str):
    """
    Overwrites the desired channel of an image with a specific value.

    Args:
        img (PIL.Image): The source image to be modified.
        new_val (int): An 8-bit integer (0-255) to set as the new channel value.
        channel (str): desired channel to be changed choices from "R" "G" "B" "A".

    Returns:
        PIL.Image: The modified image in RGBA mode.
    """
    # map for what to change, the key is channel and gets the value that should be changed
    channel_map = {"R": 0,
                   "G": 1,
                   "B": 2,
                   "A": 3}
                   
    target_clr = channel_map[channel]
    pixel_map = img.load()
    
    for col in range(img.width):
        for row in range(img.height):
            pixel = list(pixel_map[col, row])
            pixel[target_clr] = (new_val % 256)
            pixel_map[col, row] = tuple(pixel)

    return img

def color_inverter(img: Image):
    """
    inverts the color of an img
    """
    r, g, b, a = img.split()

    rgb_channel = Image.merge('RGB', (r,g,b))

    inverted_img = ImageOps.invert(rgb_channel)

    re, gr, bl = inverted_img.split()

    final_inver_img = Image.merge('RGBA', (re, gr, bl, a))

    return final_inver_img

def grayscale(img: Image):
    return ImageOps.grayscale(img)
