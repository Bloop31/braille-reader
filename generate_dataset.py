import cv2
import numpy as np
import os
import random

# Braille mapping
braille_map = {
    "a": [1], "b": [1,2], "c": [1,4], "d": [1,4,5], "e": [1,5],
    "f": [1,2,4], "g": [1,2,4,5], "h": [1,2,5], "i": [2,4], "j": [2,4,5],
    "k": [1,3], "l": [1,2,3], "m": [1,3,4], "n": [1,3,4,5], "o": [1,3,5],
    "p": [1,2,3,4], "q": [1,2,3,4,5], "r": [1,2,3,5], "s": [2,3,4],
    "t": [2,3,4,5], "u": [1,3,6], "v": [1,2,3,6], "w": [2,4,5,6],
    "x": [1,3,4,6], "y": [1,3,4,5,6], "z": [1,3,5,6]
}

# Dot positions
positions = {
    1: (20,20), 2: (20,50), 3: (20,80),
    4: (60,20), 5: (60,50), 6: (60,80)
}

os.makedirs("dataset", exist_ok=True)

for letter, dots in braille_map.items():
    folder = f"dataset/{letter}"
    os.makedirs(folder, exist_ok=True)

    for i in range(300):  # images per letter
        img = np.ones((120,120), dtype=np.uint8) * 255

        for d in dots:
            x, y = positions[d]

            # random shift
            x += random.randint(-3,3)
            y += random.randint(-3,3)

            # random radius
            r = random.randint(6,10)

            cv2.circle(img, (x,y), r, (0), -1)

        # add noise
        noise = np.random.randint(0, 30, (120,120), dtype=np.uint8)
        img = cv2.subtract(img, noise)

        # random rotation
        angle = random.randint(-10,10)
        M = cv2.getRotationMatrix2D((60,60), angle, 1)
        img = cv2.warpAffine(img, M, (120,120))

        cv2.imwrite(f"{folder}/{i}.png", img)

print("Dataset generated!")