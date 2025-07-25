import cv2 
import mediapipe as mp
import time
from collections import deque
import pygame 

dq = deque(maxlen=167)
start_time = None
num = 1

xcam, ycam = 640, 480
cap = cv2.VideoCapture(0)
cap.set(3, xcam)
cap.set(4, ycam)

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()


while True:
    try:
        _, img = cap.read() # cap.read() returns (boolean if the frame was successful, numpy array containing image data)

        rgb_frame = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame) # these two lines process the frames with face mesh 

        for count, facial_landmarks in enumerate(results.multi_face_landmarks):
            # for landmark in facial_landmarks.landmark: #must loop through .landmark, or else it won't work
                # x = int(landmark.x * xcam)
                # y = int(landmark.y * ycam)
            nose = facial_landmarks.landmark[4] 
            forehead = facial_landmarks.landmark[10]
            chin = facial_landmarks.landmark[152]
            nose_x, nose_y = int(nose.x*xcam),int(nose.y*ycam)
            forehead_x, forehead_y = int(forehead.x*xcam),int(forehead.y*ycam)
            chin_x, chin_y = int(chin.x*xcam),int(chin.y*ycam) 
            # cv2.circle(img, (nose_x,nose_y), 4, (0,255,0), -1) # input image (numpy array), center coordinates (a tuple), radius of circle, color of circle bgr, thickness (-1 fills circle)
            # cv2.circle(img, (forehead_x,forehead_y), 4, (0,255,0), -1)
            # cv2.circle(img, (chin_x,chin_y), 4, (0,255,0), -1)
            # print(f"forehead-y: {forehead.y} | forehead-z: {forehead.z}")
            # print(f"nose: {nose.y} | nose-z: {nose.z}")
            # print(f"chin: {chin.y} | chin-z: {chin.z}")
            
            # print(f"y-chin to nose: {abs(chin.y - nose.y)}")
            dq.append(abs(chin.y-nose.y))
            if len(dq) > 0:
                avg = sum(dq) / len(dq)
            #funny how when i scroll shorts on desktop, my head subconciously dips and it triggers the program
            if avg > 0.08:
                txt = "Focused"
            else:
                txt = "Distracted"
            a = facial_landmarks.landmark[103]
            leftheadx, leftheady = int(a.x * xcam), int(a.y * ycam)
            if txt == "Distracted":
                cv2.putText(
                    img=img, 
                    text=txt, 
                    org=(30, 50),            # Bottom-left corner position
                    fontFace=cv2.FONT_HERSHEY_SIMPLEX, 
                    fontScale=1.0, 
                    color=(0, 0, 255),       # Green color in BGR format
                    thickness=2,
                    lineType=cv2.LINE_AA     # Anti-aliased text
                )
                if start_time is None:
                    start_time = time.time()
                    pygame.mixer.init()
                    pygame.mixer.music.load("motivation.wav")
                    pygame.mixer.music.play(loops=-1)
                if time.time() - start_time > 5:
                    
                    if num ==1:
                        cv2.putText(
                        img=img, 
                        text="GET OFF YOUR PHONE", 
                        org=(leftheadx-100, leftheady),           # forehad position
                        fontFace=cv2.FONT_HERSHEY_SIMPLEX, 
                        fontScale=1.0, 
                        color=(255, 0, 0),       # blue color in BGR format
                        thickness=2,
                        lineType=cv2.LINE_AA     # Anti-aliased text
                    )
                        num=2
                    elif num ==2:
                        cv2.putText(
                        img=img, 
                        text="GET OFF YOUR PHONE", 
                        org=(leftheadx-100, leftheady),           # forehad position
                        fontFace=cv2.FONT_HERSHEY_SIMPLEX, 
                        fontScale=1.0, 
                        color=(0, 0, 255),       # blue color in BGR format
                        thickness=2,
                        lineType=cv2.LINE_AA     # Anti-aliased text
                    )
                        num=1    
            else:
                cv2.putText(
                    img=img, 
                    text=txt, 
                    org=(30,50),            # forehead position
                    fontFace=cv2.FONT_HERSHEY_SIMPLEX, 
                    fontScale=1.0, 
                    color=(0, 255, 0),       # Green color in BGR format
                    thickness=2,
                    lineType=cv2.LINE_AA     # Anti-aliased text
                )
                start_time = None
                try:
                    pygame.mixer.music.stop()
                except:
                    pass

                
                # when head shifts up, and chin to nose increases
            # when head shiftst down, chin to nose decreases usually at a 10.5, goes down to 8.5l
            # we take a cumalative average of the first 3 seconds
            # ultra slouch gives 0.07
            # mid slouch gives 0.074
            # upright gives 0.08
            # close to camera hunchback gives 0.055
            # looking at right side gives 0.08
            # regular is about 0.115, laxed position 0.111, kinda slouched 0.107
            # we can continously take averages every 10 seconds starting each second, and when it dips below 0.09, the chances are you are watching your phone. It also takes out top 2, and bottom 2.
            # cv2.rectangle(img, (facial_landmarks.landmark[54].x, facial_landmarks.landmark[54].y), (facial_landmarks.landmark[379].x, facial_landmarks.landmark[379].y), (0, 255, 0), 2)
        cv2.imshow("Image", img)
        cv2.waitKey(1)
    except:
        pass


    # problem: 0.1 is only for me, could differ from person to person, gonna have to change everything dynmaic to face dimensions
    # could be solveable through face calibration taking initial scan number average as the distance from nose to forehead

    # have it play some sound