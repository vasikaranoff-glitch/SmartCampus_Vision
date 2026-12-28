import cv2
camera=cv2.VideoCapture(0)

if not camera.isOpened():
    print("camera not opened")
    raise SystemExit
while True:
    success,frame= camera.read()

    if not success:
        print("Camera not opened")
        break
    cv2.imshow("Webcam",frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


camera.release()
cv2.destroyAllWindows()    
