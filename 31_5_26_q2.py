import cv2
import matplotlib.pyplot as plt

src = cv2.imread('mona_lisa.jpeg')

rgb_image = cv2.cvtColor(src, cv2.COLOR_BGR2RGB)

plt.imshow(rgb_image)
plt.title("RGB Image")
plt.axis('off')
plt.show()