
import cv2 as cv
import os
import numpy as np
import matplotlib.pyplot as plt


def callback(input):
    pass

# This function creates a 2D Gaussian kernel.
# size = the width and height of the kernel.
# sigma = controls how spread out the Gaussian values are.
def gaussianKernel(size, sigma):

    # Creates a 1D Gaussian kernel using OpenCV.
    # It returns a column of numbers.
    kernel = cv.getGaussianKernel(size, sigma)

    # Combines the 1D kernel with itself.
    # This creates a 2D kernel (a matrix of numbers).
    kernel = np.outer(kernel, kernel)

    # Sends the finished 2D kernel back.
    return kernel


# This function creates and displays the Gaussian kernel.
def gaussianFiltering():

    # Gets the current working folder of this Python program.
    root = os.getcwd()

    # Joins the folder path with the image file name.
    imgpath = os.path.join(root, 'demoImage//cutepic1.jpeg')

    # Reads the image from the given path.
    # OpenCV reads the image in BGR color format.
    img = cv.imread(imgpath)

    # Sets the kernel size to 51.
    # This means the kernel will be 51 rows by 51 columns.
    n = 51

    # Creates a figure where we will display our graphs.
    fig = plt.figure()

    # Divides the figure into:
    # 1 row, 2 columns, and selects the first position.
    plt.subplot(121)

    # Calls our function to create a 51x51 Gaussian kernel.
    # Sigma is 10, which controls how spread out the values are.
    kernel = gaussianKernel(n, 2)

    # Displays the 2D kernel as an image.
    # viridis controls the colors used to show the values.
    plt.imshow(kernel, cmap='viridis')

    # Adds a title above the first graph.
    plt.title("2D Gaussian Kernel")

    # Adds another graph in the second position.
    # 1 row, 2 columns, position 2.
    # projection='3d' allows us to display a 3D graph.
    ax = fig.add_subplot(122, projection='3d')

    # Creates numbers from 0 to 50 for the X-axis.
    x = np.arange(0, n, 1)

    # Creates numbers from 0 to 50 for the Y-axis.
    y = np.arange(0, n, 1)

    # Creates coordinate grids from x and y.
    # These grids help us position every kernel value in 3D.
    x, y = np.meshgrid(x, y)

    # Draws the Gaussian kernel as a 3D surface.
    # x and y show the positions.
    # kernel contains the heights (Z values).
    ax.plot_surface(x, y, kernel, cmap='viridis')

    # Adds a title above the second graph.
    ax.set_title("3D Gaussian Kernel")

    # Displays both graphs on the screen.
    plt.show()
    winName='gaus Filter'
    cv.namedWindow(winName)
    cv.createTrackbar('sigma',winName,1,20,callback)
    scale = 0.5
    height,width=img.shape[:2]
    width=int(width*scale)  
    height=int(height*scale)
    img=cv.resize(img,(width,height))

    while True:
        if cv.waitKey(1)==ord('q'):
            break
    sigma=cv.getTrackbarPos('sigma',winName)
    imgfilter=cv.GaussianBlur(img,(n,n),sigma)
    cv.imshow(winName,imgfilter)

cv.destroyAllWindows()


# Calls the function so the code can run.
gaussianFiltering()
