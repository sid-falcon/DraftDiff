import cv2
import numpy as np
import torch
import matplotlib.pyplot as plt

img1 = cv2.imread("C:/Apps/Python/proj/ps1/test3_A.png")
img2 = cv2.imread("C:/Apps/Python/proj/ps1/test3_B.png")

bg1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
bg2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

_, bin1 = cv2.threshold(bg1, 200, 255, cv2.THRESH_BINARY)
_, bin2 = cv2.threshold(bg2, 200, 255, cv2.THRESH_BINARY)

y = img1.shape[0]
x = img1.shape[1]

diff = bin2.astype(np.int16) - bin1.astype(np.int16)

o1 = img2.copy()

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
k2 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))

add_mask = (diff < 0)
del_mask = (diff > 0)

add_zone = cv2.dilate(add_mask.astype(np.uint8), kernel)
del_zone = cv2.dilate(del_mask.astype(np.uint8), kernel)
mod_mask = ((add_mask.astype(np.uint8) & del_zone) | (del_mask.astype(np.uint8) & add_zone)).astype(bool)

o1[add_mask] = [0,150,0]
o1[del_mask] = [0,0,150]
o1[mod_mask] = [0,130,130]

while True:
    prev = o1.copy()
    
    mod_zone = cv2.dilate(mod_mask.astype(np.uint8), k2)
    final_yellow = ((add_mask.astype(np.uint8) & mod_zone) | 
                    (del_mask.astype(np.uint8) & mod_zone)).astype(bool)
    # final_yellow = (add_mask.astype(np.uint8) & del_mask.astype(np.uint8) & mod_zone).astype(bool)
    o1[final_yellow] = [0, 130, 130]
    
    mod_mask = (o1[:,:,1] == 130) & (o1[:,:,2] == 130) & (o1[:,:,0] == 0)
    
    if np.array_equal(o1, prev):
        break

# for i in range(0, img1.shape[0]):
#     for j in range(0, img1.shape[1]):
#         diff = img2[i][j].astype(np.int16) - img1[i][j].astype(np.int16)
#         if (diff<-50).all():
#             img2[i][j] = [0, 255, 0]
#         elif(diff > 100).all():
#             img2[i][j] = [0, 0, 255]

# edges = cv2.Canny(o1, y, x)

blur = cv2.GaussianBlur(o1, (1,1), 1)

so = cv2.addWeighted(
    o1, 2,
    blur, -0.04,
    -30
)

plt.imshow(cv2.cvtColor(so, cv2.COLOR_BGR2RGB))
plt.show()
cv2.namedWindow("finale", cv2.WINDOW_NORMAL)

# cv2.imshow("finale", so)
# cv2.waitKey(0)
# print(kernel)
