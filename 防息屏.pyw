import ctypes
import threading
import time
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw

class KeepAwake:
    def __init__(self):
        self.running = False
        self.icon = None
        
    def prevent_sleep(self):
        ES_CONTINUOUS = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        ES_DISPLAY_REQUIRED = 0x00000002
        
        while self.running:
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )
            time.sleep(30)
        
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    
    def start_prevent(self, icon, item):
        if not self.running:
            self.running = True
            threading.Thread(target=self.prevent_sleep, daemon=True).start()
            icon.title = "防息屏 (运行中)"
    
    def stop_prevent(self, icon, item):
        self.running = False
        icon.title = "防息屏 (已停止)"
    
    def quit_app(self, icon, item):
        self.running = False
        icon.stop()
    
    def create_image(self):
        width = 64
        height = 64
        image = Image.new('RGB', (width, height), 'white')
        dc = ImageDraw.Draw(image)
        dc.ellipse([16, 16, 48, 48], fill='green', outline='darkgreen')
        return image
    
    def run(self):
        menu = Menu(
            MenuItem('启动防息屏', self.start_prevent, default=True),
            MenuItem('停止防息屏', self.stop_prevent),
            MenuItem('退出', self.quit_app)
        )
        
        self.icon = Icon("防息屏", self.create_image(), "防息屏 (已停止)", menu)
        self.icon.run()

if __name__ == '__main__':
    app = KeepAwake()
    app.run()
