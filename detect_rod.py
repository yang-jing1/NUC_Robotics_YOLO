import cv2
from ultralytics import YOLO

# 加载模型
model = YOLO("best.pt") 

# 打开摄像头
cap = cv2.VideoCapture(0)

# 设置窗口名字，这样它就不会乱跳了
window_name = "Yiyi's Robot Vision"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

print("正在开启视觉识别，请确保是英文输入法，按 'q' 键退出...")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # 这里的 show=False，我们要用 OpenCV 自己来显示，更稳定
    results = model.predict(source=frame, conf=0.65, show=False, verbose=False)

    # 把画好框的图拿出来
    annotated_frame = results[0].plot()

    # 显示画面
    cv2.imshow(window_name, annotated_frame)

    # 关键：这行代码会监听键盘，10毫秒内按 q 就退出
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()