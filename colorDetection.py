import numpy as np
import cv2

# ativar a camera
webcam = cv2.VideoCapture(0)

while (1):
    _, imageframe = webcam.read()
    #converter BGR oara espaço de cor HSV
    hsv = cv2.cvtColor(imageframe, cv2.COLOR_BGR2HSV)

    # define o intervalo para a cor vermelha
    red_lower = np.array([136, 87, 111], np.uint8)
    red_upper = np.array([180, 255, 255], np.uint8)

    #define a máscara para a cor vermelha
    red_mask = cv2.inRange(hsv, red_lower, red_upper)

    #cor verde
    green_lower = np.array([25, 52, 72], np.uint8)
    green_upper = np.array([102, 255, 255], np.uint8)
    green_mask = cv2.inRange(hsv, green_lower, green_upper)

    #cor azul
    blue_lower = np.array([94, 80, 2], np.uint8)
    blue_upper = np.array([120, 255, 255], np.uint8)
    blue_mask = cv2.inRange(hsv, blue_lower, blue_upper)

    #para detectar apenas essa cor especifica
    kernal = np.ones((5, 5), "uint8")

    #cor vermelha
    red_mask = cv2.dilate(red_mask, kernal)
    red_res = cv2.bitwise_and(imageframe, imageframe, mask=red_mask)

    #cor verde
    green_mask = cv2.dilate(green_mask, kernal)
    green_res = cv2.bitwise_and(imageframe, imageframe, mask=green_mask)

    #cor azul
    blue_mask = cv2.dilate(blue_mask, kernal)
    blue_res = cv2.bitwise_and(imageframe, imageframe, mask=blue_mask)

    #criando contorno para rastrear a cor vermelha
    contours, hierarchy = cv2.findContours(red_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    for pic, contour in enumerate(contours):
        area = cv2.contourArea(contour)
        if (area > 300):
            x, y, w, h = cv2.boundingRect(contour)
            imageframe = cv2.rectangle(imageframe, (x, y), 
                                                   (x + w, y + h), 
                                                   (0, 0, 255), 2)
            cv2.putText(imageframe, "Red Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255))

    #criando contorno para rastrear a cor verde
    contours, hierarchy = cv2.findContours(green_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    for pic, contour in enumerate(contours):
        area = cv2.contourArea(contour)
        if (area > 300):
            x, y, w, h = cv2.boundingRect(contour)
            imageframe = cv2.rectangle(imageframe, (x, y), 
                                                   (x + w, y + h), 
                                                   (0, 255, 0), 2)
            cv2.putText(imageframe, "Green Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0))

    #criando contorno para rastrear a cor azul
    contours, hierarchy = cv2.findContours(blue_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    for pic, contour in enumerate(contours):
        area = cv2.contourArea(contour)
        if (area > 300):
            x, y, w, h = cv2.boundingRect(contour)
            imageframe = cv2.rectangle(imageframe, (x, y), 
                                                   (x + w, y + h), 
                                                   (255, 0, 0), 2)
            cv2.putText(imageframe, "Blue Colour", (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 0, 0))

    # final run loop
    cv2.imshow("Color Detection", imageframe)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        webcam.release()
        cv2.destroyAllWindows()
        break

    