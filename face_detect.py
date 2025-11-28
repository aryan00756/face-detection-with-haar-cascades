import cv2 as cv 

img = cv.imread("group pic 1.jpg")
cv.imshow("image", img)

gray = cv.cvtColor(img , cv.COLOR_BGR2GRAY)
cv.imshow("gray", gray)

haar_cascade = cv.CascadeClassifier("haar_face.xml")

face_rect = haar_cascade.detectMultiScale(gray , scaleFactor=1.1 , minNeighbors=3)

print(f'number of face found = {len(face_rect)}')

for (x,y ,w,h) in face_rect:
    cv.rectangle(img, (x,y) , (x+w,y+h) ,(0,255,0) ,thickness=1)

cv.imshow("detected faces " , img)

cv.waitKey(0)