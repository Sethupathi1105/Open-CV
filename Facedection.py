# -*- coding: utf-8 -*-
"""
Created on Wed Sep 17 08:13:45 2025

@author: Sudhakar
"""

import cv2
import numpy as np

img=cv2.imread(r"C:\Users\Sudhakar\Facedect\virat.jpg")

cv2.imshow("My_Image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

#RGB to GRAY
Gray_img=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow("My_Image",Gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

Resized_img=cv2.resize(img,(300,600))
cv2.imshow("My_Image",Resized_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

Height=img.shape[0]
width=img.shape[1]
channels=img.shape[2]

Cropping_img=img[100:800,100:800] 
cv2.imshow("My_Image",Cropping_img)
cv2.waitKey(0)
cv2.destroyAllWindows() 

cv2.imwrite("virat_2025.jpg",Cropping_img)

Blurred_img=cv2.GaussianBlur(img,(7,7),1)
cv2.imshow("My_Image",Blurred_img)
cv2.waitKey(0)
cv2.destroyAllWindows() 

Kernal=np.array([[-1,-1,-1],
                 [-1,9,-1],
                 [-1,-1,-1]])
Sharpen_img=cv2.filter2D(img,-1, Kernal)
cv2.imshow("My_Image",Sharpen_img)
cv2.waitKey(0)
cv2.destroyAllWindows() 

edges=cv2.Canny(img, 100,200)
cv2.imshow("My_Image",edges)
cv2.waitKey(0)
cv2.destroyAllWindows() 

Center=(width/2,Height/2)
Angle_90=90
Angle_180=180
Angle_270=270
scale=1.0

X=cv2.getRotationMatrix2D(Center, Angle_90, scale)
img_90=cv2.warpAffine(img,X,(width, Height))
cv2.imshow("My_Image",img_90)
cv2.waitKey(0)
cv2.destroyAllWindows()



X=cv2.getRotationMatrix2D(Center, Angle_180, scale)
img_180=cv2.warpAffine(img,X,(width, Height))
cv2.imshow("My_Image",img_180)
cv2.waitKey(0)
cv2.destroyAllWindows()

X=cv2.getRotationMatrix2D(Center, Angle_270, scale)
img_270=cv2.warpAffine(img,X,(width, Height))
cv2.imshow("My_Image",img_270)
cv2.waitKey(0)
cv2.destroyAllWindows()





