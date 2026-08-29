### MapleStory LieDetector
![LieDetector](LieDetector.png)



### Usage
```shell
python lieDetector.py
```
The program runs silently in the background.
When the LIE DETECTOR window appears, it takes control of your mouse for 20 seconds, automatically following the white shape at the center of the screen.

### Notice
This project is designed specifically for Artale.
To ensure proper functionality, replace all pyautogui calls with Win32 SendInput for mouse and keyboard control.
