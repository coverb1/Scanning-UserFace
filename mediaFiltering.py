# OpenCV helps us work with images and videos.
import cv2 as cv
# os helps Python work with files and folders on your computer.
import os
import matplotlib.pyplot as plt
# NumPy helps us work with numbers and arrays.
import numpy as np

def medianFiltering():
    root=os.getcwd()
    imgPath=os.path.join(root,"demoImage\\cutepic1.jpeg")
    img=cv.imread(imgPath)
    imgRGB=cv.cvtColor(img,cv.COLOR_BGR2RGB)

# This line creates another copy of your original image.s
    noisImg=imgRGB.copy()
# It determines how much noise we want to add to the image.
    noiseProb=0.05
# This line creates random numbers for the image 0 and 1
# noisImg.shape[0]: This gives us the height of the image.
# noisImg.shape[1]:This gives us the width of the image.
    noise = np.random.rand(noisImg.shape[0], noisImg.shape[1])
    # This line changes some pixels to black.
    # This checks which random numbers are smaller than 0.025
    noisImg[noise<noiseProb/2]=0
    # This line changes some pixels to white.
    noisImg[noise>1-noiseProb/2]=255

    plt.figure()
    plt.subplot(121)
    plt.imshow(noisImg)

    plt.show()

medianFiltering()