### MapleStory LieDetector
Since the lie detector challenge is notoriously difficult for players, this lightweight tool provides an easy way to automatically pass the test.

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
