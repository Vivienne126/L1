import cv2
image=cv2.imread("panda.jpg")

#Resize the window to specific size without resizing the image
cv2.namedWindow("window",cv2.WINDOW_NORMAL)
cv2.resizeWindow("window",800,500)

#Display the image in resize window
cv2.imshow("window",image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"The image dimensions are{image.shapea}")