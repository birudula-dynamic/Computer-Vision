import cv2
import matplotlib.pyplot as plt
#--------------------LOAD IMAGE---------
img =cv2.imread(r"C:\Users\dainu\OneDrive\Pictures\w1.jpg")
if img is None:
    print("Image not found!")
    exit()

else:
        print("Image loaded succesfully:",img.shape)
        cv2.imshow("myimage",img);
        cv2.waitKey(0);
        cv2.destroyAtWindows();

#--------------CONSTRAST ADJUSTMENT-----------

alpha = 1.5 #constrast
beta = 0    #brightness

contract_img=cv2.convertScaleAbs(img,alpha=alpha,beta=beta)
cv2.imwrite("contrast_output.jpg",contrast_img)

#----------HISTOGRAM PROCESSING---------------

color=('b','g','r')
to be continued


