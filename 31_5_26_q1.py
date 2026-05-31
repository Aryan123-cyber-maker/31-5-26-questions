#hsv

import cv2
src = cv2.imread('mona_lisa.jpeg')

hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)

cv2.imshow("HSV image", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()
