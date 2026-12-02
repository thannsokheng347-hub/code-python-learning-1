import cv2

img = cv2.imread("OpenCVTest/OpenCVTest/reze.jpg")

resized = cv2.resize(img,(1080,1080))
cv2.imshow("Resized",resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

