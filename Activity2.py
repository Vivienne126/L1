import cv2
image=cv2.imread("panda.jpg")
grey_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
resize_image=cv2.resize(grey_image,(224,224))
cv2.imshow("window",resize_image)

key=cv2.waitKey(0)
if key== ord("s"):
    cv2.imread("My_first_image.jpg" , resize_image)
    print("Image is saved")
else:
    print("Image not saved")
cv2.destroyAllWindows()