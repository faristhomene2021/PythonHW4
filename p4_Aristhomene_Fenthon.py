#Fenthon Aristhomene
#z23597968
#Question 4

import numpy as np
import matplotlib.pyplot as plt


#image_blur.py code
def image_load(filename):
    """Load an image file into an ndarray."""
    return plt.imread(filename)


def image_save(filename, img):
    """Save an image img into a file with a given name filename."""
    plt.imsave(filename, img)


def img_blur(img, weights):
    """ A faster implementation for weighted blurring with numpy.
    img is the image ndarray
    weights is the n x n matrix used for the convolution, i.e. the weights.
    """
    (h, w, _) = img.shape
    hoffsets = np.arange(weights.shape[1], dtype=np.int32) - int(weights.shape[1] / 2)
    voffsets = np.arange(weights.shape[0], dtype=np.int32) - int(weights.shape[0] / 2)
    sums = np.zeros(img.shape, dtype=np.float64)
    total_weight = 0
    for i in voffsets:
        for j in hoffsets:
            # print(i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2))
            weight = weights[i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2)]
            total_weight += weight
            # slice ranges for img and for the blurred image array, sums
            tsum = (max(0, i),min(h + i, h), max(0,j), min(w+j, w))
            ta = (max(0,-i), min(h, h-i), max(0, -j), min(w-j,w))
            (sr0, sr1, sc0, sc1) = tsum
            (ar0, ar1, ac0, ac1) = ta
            # update weighted sum with the current slice and current weight:
            sums[sr0:sr1, sc0:sc1] += img[ar0:ar1, ac0:ac1].astype(np.float64) * weight
    # scale each pixel value by 1/total_weight
    b = (sums / total_weight).astype(np.uint8)  # convert pixel values to uint8
    return b

PHOTO_FILE = "MichiganBand.jpg"               #photo
OUTPUT_FILE = "MichiganBand_miniature.png"    #photo with miniature effect

#blur size for each slice
BLUR_SIZES = [21, 15, 11, 7, 3, 1, 1, 3, 7, 11, 15, 21]

#Part a
def img_miniature(img, blur_sizes):
    """return new image with each slice blurred by size in blur_sizes"""
    #copy img so the original isn't changed
    result = img.copy()

    #height of the image and of one slice
    height = img.shape[0]
    slice_height = height // len(blur_sizes)

    #blur each slice with its size
    for i, size in enumerate(blur_sizes):
        start = i * slice_height

        if i == len(blur_sizes) - 1:
            end = height
        else:
            end = (i + 1) * slice_height

        if size > 1:
            blur = img_blur(img, np.ones((size, size)))
            result[start:end] = blur[start:end]

    return result

#Part b
def main():
    """load the photo and apply the miniature effect then save"""
    img = image_load(PHOTO_FILE)
    miniature = img_miniature(img, BLUR_SIZES)
    image_save(OUTPUT_FILE, miniature)
    print("Saved", OUTPUT_FILE)

main()