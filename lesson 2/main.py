import cv2
import numpy as np

#adding images
# img1 = cv2.imread('person.png')
# img2 = cv2.imread('pika1.png')
# weighted_sum = cv2.addWeighted(img1,0.5,img2,0.4,0)
# cv2.imshow('weighted image',weighted_sum)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#subtracting images
# img1 = cv2.imread('pika2.png')
# img2 = cv2.imread('person.png')
# sub = cv2.subtract(img1,img2)
# cv2.imshow('subtracted',sub)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#resizing images
# img = cv2.imread('pika1.png',1)
# cv2.imshow('image',img)
# resized = cv2.resize(img,(500,250))
# cv2.imshow('reduced image',resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#erosion of an image
# img = cv2.imread('pika1.png',1)
# #kernel is used for addition as an input
# kernel = np.ones((5,5),np.uint8)
# image = cv2.erode(img,kernel)
# cv2.imshow('eroded image',image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#blurring of an image
# img = cv2.imread('pika1.png',1)
# cv2.imshow('normal image',img)
# cv2.waitKey(0)
# #gaussian blur
# gaussian = cv2.GaussianBlur(img,(15,15),0)
# cv2.imshow('gaussian blurring',gaussian)
# cv2.waitKey(0)
# #median blur
# median = cv2.medianBlur(img,5)
# cv2.imshow('median blurring',median)
# cv2.waitKey(0)
# #bilateral blur
# bilateral = cv2.bilateralFilter(img,9,75,75)
# cv2.imshow('bilateral blur',bilateral)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#adding borders aroung an image
#cv2.copyMakeBorder(image, top, bottom, left, right, borderType, colorValue)
# SOLID Border around an image
# img = cv2.imread('pika1.png',1)
# borderimg = cv2.copyMakeBorder(img,10,10,10,10,cv2.BORDER_CONSTANT,value = 1)
# cv2.imshow('bordered image',borderimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#reflective border around an image
img = cv2.imread('pika1.png',1)
borderimg = cv2.copyMakeBorder(img,50,50,50,50,cv2.BORDER_REFLECT)
#create a resizable window and set its size
cv2.namedWindow('bordered image',cv2.WINDOW_NORMAL)
cv2.resizeWindow('bordered image',800,600)
#display image
cv2.imshow('bordered image',borderimg)
cv2.waitKey(0)
cv2.destroyAllWindows()
