import cv2

image = cv2.imread('mona_lisa.jpeg')
image = cv2.copyMakeBorder(image, 10, 10, 10, 10, cv2.BORDER_CONSTANT, value=[0, 0, 255])

cv2.imshow('Image with Border', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
