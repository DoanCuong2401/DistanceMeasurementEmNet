import cv2
import numpy as np
import math
 
# ==== Camera parameters (thay bằng calibration thật) ====
f_x = 800.0
f_y = 800.0
c_x = 320.0
c_y = 240.0
 
# Giả định khoảng cách từ camera đến vật (cm)
Z_cm = 40.0  
 
points = []
 
def pixel_to_world(x_px, y_px, Z_cm):
    """Chuyển pixel -> toạ độ 3D"""
    X = (x_px - c_x) * Z_cm / f_x
    Y = (y_px - c_y) * Z_cm / f_y
    Z = Z_cm
    return np.array([X, Y, Z])
 
def mouse_callback(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        if len(points) > 2:
            points = points[-2:]  # chỉ giữ 2 điểm
 
cap = cv2.VideoCapture(0)
cv2.namedWindow("frame")
cv2.setMouseCallback("frame", mouse_callback)
 
while True:
    ret, frame = cap.read()
    if not ret:
        break
 
    # vẽ các điểm đã chọn
    for p in points:
        cv2.circle(frame, p, 6, (0,0,255), -1)
 
    # nếu có 2 điểm thì tính khoảng cách
    if len(points) == 2:
        P1 = pixel_to_world(points[0][0], points[0][1], Z_cm)
        P2 = pixel_to_world(points[1][0], points[1][1], Z_cm)
        d = np.linalg.norm(P1 - P2)
        cv2.putText(frame, f"Distance: {d:.1f} cm",
                    (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        cv2.line(frame, points[0], points[1], (0,255,0), 2)
 
    cv2.imshow("frame", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC thoát
        break
 
cap.release()
cv2.destroyAllWindows()