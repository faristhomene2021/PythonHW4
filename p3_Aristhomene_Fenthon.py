#Fenthon Aristhomene
#z23597968
#Question 3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys

def image_load(filename):
    return plt.imread(filename)

#Part a
def convert_bw(img):
    """return B/W version of img"""
    gray = np.uint8(img.mean(axis=2))       
    return np.dstack((gray, gray, gray))   

#Part b
def image_gen(file1, steps=30):
    """Generator for image arrays"""
    img1 = image_load(file1)
    img2 = convert_bw(img1)
    if img1.shape != img2.shape:
        print("Error: the two images have different shapes", file=sys.stderr)
        exit(2)

    # go from img1 to img2 than back to img1. s varies from 0 to 1 and then back to 0:
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    # get a  new image as a combination of img1 and img2
    while True:             # repeat all images in a loop
        for img in images:
            yield img

#Part c
fig = plt.figure()
# create image plot and indicate this is animated. Start with an image
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none', animated=True)

# the two images must have the same shape:
imggen = image_gen("florida-keys-800-480.jpg", steps=30)

# updatefig is called for each frame, each update interval:
def updatefig(*args):
    global imggen
    img_array = next(imggen)     # get next image animation frame
    im.set_array(img_array)       # set it. FuncAnimation will display it
    return (im,)

# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
plt.title("Color to Black and White Transition\nFenthon A.")
plt.show()