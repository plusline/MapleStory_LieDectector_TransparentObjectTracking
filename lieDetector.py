import cv2
import numpy as np
import pyautogui
import time

def follow_white_shape(debug=True):
    while True:
        LieDetector = checkLieDetector()
        if LieDetector is None:
            print("No target detected, keep checking...")
            time.sleep(1)
            continue
        X, Y, W, H = LieDetector
        
        
        # 初始化追蹤器
        # CSRT (精度高，但速度慢)
        tracker = cv2.TrackerCSRT_create()
        # KCF (速度快，精度中等)
        #tracker = cv2.TrackerKCF_create()
        # MOSSE (超快，但精度低)
        #tracker = cv2.legacy.TrackerMOSSE_create()
         
        screenshot = pyautogui.screenshot(region=(X, Y, W, H))
        frame = np.array(screenshot)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (0,0,250), (0,0,255))

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        test = sorted([cv2.contourArea(c) for c in contours])
        print(test[-3:])
        contours = [
            c for c in contours
            if 500 < cv2.contourArea(c) < 3000
            and 0.8 < (cv2.boundingRect(c)[2] / cv2.boundingRect(c)[3]) < 1.2
            ]

        print([cv2.contourArea(c) for c in contours])
        if len(contours)!=1:
            continue
        print("tracking")

        x,y,w,h = cv2.boundingRect(contours[0])
        bbox = (x,y,w,h)
        print(bbox, frame.shape)
        tracker.init(frame, bbox)
        
        failCount = 0
        start_time = time.time()
        # 持續追蹤
        while True:
            screenshot = pyautogui.screenshot(region=(X, Y, W, H))
            frame = np.array(screenshot)
            frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

            success, bbox = tracker.update(frame)
            if success:
                x, y, w, h = [int(v) for v in bbox]
                cx, cy = x + w//2, y + h//2
                pyautogui.moveTo(X+cx, Y+cy)
                #print(f"Following circle at ({X+cx}, {Y+cy})")
            else:
                failCount += 1
            if failCount > 5:
                print("failCount")
                break
            else:
                failCount = 0
                
            # 15 秒後自動結束
            if time.time() - start_time > 25:
                print("Tracking finished (15 seconds).")
                break

            
            #time.sleep(0.001)
        print("end of tracking")


        
def checkLieDetector(threshold=0.4, debug=False):
    # 讀取模板
    template = cv2.imread("LieDetector.png", cv2.IMREAD_GRAYSCALE)
    h, w = template.shape[:2]

    # 截取螢幕 (大圖)
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    img2 = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)

    # 模板匹配
    result = cv2.matchTemplate(img2, template, cv2.TM_CCOEFF_NORMED)

    # 找到最佳匹配位置
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # 判斷是否夠相似
    if max_val >= threshold:
        top_left = max_loc
        bottom_right = (top_left[0] + w, top_left[1] + h)

        # 畫出匹配框 (除錯用)
        if debug:
            debug_img = frame.copy()
            cv2.rectangle(debug_img, top_left, bottom_right, (0,255,0), 2)
            cv2.imshow("Template Matching Result", debug_img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

        # 回傳 bounding box
        return (top_left[0], top_left[1], w, h)
    else:
        print("No good match found")
        return None


if __name__ == "__main__":
    while True:
        follow_white_shape()
