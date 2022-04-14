import face_recognition as fc
import cv2


img_elon = fc.load_image_file('image/elon_musk1.jpg')
img_elon = cv2.cvtColor(img_elon, cv2.COLOR_BGR2RGB)

test_img_elon = fc.load_image_file('image/elon_musk2.jpg')
test_img_elon = cv2.cvtColor(test_img_elon, cv2.COLOR_BGR2RGB)


img_loc = fc.face_locations(img_elon)[0]
encode_img_elon = fc.face_encodings(img_elon)[0]

cv2.rectangle(img_elon, (img_loc[3], img_loc[0]), (img_loc[1], img_loc[2]), (0, 0, 255), 2)


img_loc1 = fc.face_locations(test_img_elon)[0]
encode_img_elon1 = fc.face_encodings(test_img_elon)[0]

cv2.rectangle(test_img_elon, (img_loc1[3], img_loc1[0]), (img_loc1[1], img_loc1[2]), (0, 0, 255), 2)


results = fc.compare_faces([encode_img_elon], encode_img_elon1)
img_distance = fc.face_distance([encode_img_elon], encode_img_elon1)
print(results, img_distance)

cv2.putText(test_img_elon, f'{results} {img_distance}', (50, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0))

cv2.imshow("Elon Musk", img_elon)
cv2.imshow("Elon musk test", test_img_elon)
cv2.waitKey(0)