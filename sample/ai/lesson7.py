import cv2
image=cv2.imread("image.png")
cv2.namedWindow("Loading Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Loaded Image",800,500)
cv2.imshow("Loaded image", image)
print(f"image demensions:{image.shape}")
cv2.waitKey(0)
cv2.destroyAllWindows()