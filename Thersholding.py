import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import os

def thursholdinng():
    root=os.getcwd()
    imgPath=os.path.join(root,"demoImage\\cutepic1.jpeg")
    img=cv.imread(imgPath)
    imgGray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# Creating a histogram
# [imgGray]: The image we want to study.
# None: Do not use a mask. Study the whole image.
# [255]: Number of histogram bins (groups).
# [0, 256]: Pixel brightness range, from 0 to 255.
    hist=cv.calcHist([imgGray],[0],None,[256],[0,256])
    plt.figure()
    plt.plot(hist)
    plt.xlabel('bins')
    plt.ylabel('# of pixels')
    plt.show()

# creating a list of five different thresholding methods available in OpenCV
# Each method changes pixels differently.
# THRESH_BINARY	Bright pixels become white; dark pixels become black.
    thresOpt=[cv.THRESH_BINARY,
            #   THRESH_BINARY_INV	Bright pixels become black; dark pixels become white.
              cv.THRESH_BINARY_INV,
            #   THRESH_TOZERO	Dark pixels become black; bright pixels stay unchanged.
              cv.THRESH_TOZERO,
            #   THRESH_TOZERO_INV	Bright pixels become black; dark pixels stay unchanged.
              cv.THRESH_TOZERO_INV,
            #   THRESH_TRUNC	Bright pixels are reduced to 127; dark pixels stay unchanged.
              cv.THRESH_TRUNC
              ]
    # Here, you are creating names for the thresholding methods.
    # names for those methods.
    thresNames = [
    'binary',
    'binaryInv',
    'toZero',
    'toZeroInv',
    'trunc'
]
    plt.figure()
    plt.subplot(231)
    plt.imshow(imgGray,cmap='gray')

    for i in range(len(thresOpt)):
        plt.subplot(2,3,i+2)
        ret,imgThres=cv.threshold(imgGray,70,255,thresOpt[i])

        plt.imshow(imgThres,cmap='gray')
        plt.title(thresNames[i])

    plt.show()



thursholdinng()