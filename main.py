import tkinter as tk
from tkinter import messagebox
from pynput import keyboard
import threading


class InputMonitor:
    def __init__(self):
        self.recorded_input = []
        self.listener = None
        self.root = tk.Tk()
        self.root.withdraw()  # 隐藏主窗口

    def on_press(self, key):
        try:
            # 记录可打印字符
            self.recorded_input.append(key.char)
        except AttributeError:
            # 处理特殊按键
            if key == keyboard.Key.space:
                self.recorded_input.append(' ')
            elif key == keyboard.Key.enter:
                self.recorded_input.append('\n')
            elif key == keyboard.Key.backspace and self.recorded_input:
                self.recorded_input.pop()

    def show_result(self):
        if self.listener:
            self.listener.stop()

        input_text = ''.join(self.recorded_input)

        # 创建显示窗口
        result_window = tk.Toplevel()
        result_window.title("监控结果")

        tk.Label(result_window, text="监控到的输入内容:").pack(pady=5)
        text_widget = tk.Text(result_window, height=10, width=50)
        text_widget.pack(padx=10, pady=5)
        text_widget.insert(tk.END, input_text)
        text_widget.config(state=tk.DISABLED)

        # 显示警告消息
        messagebox.showwarning(
            "安全警告",
            "你的输入内容已被监视，正在发送给你的老板",
            parent=result_window
        )

        tk.Button(result_window, text="关闭", command=result_window.destroy).pack(pady=5)

        # 启动主事件循环
        self.root.mainloop()

    def start_monitoring(self):
        self.recorded_input = []
        self.listener = keyboard.Listener(on_press=self.on_press)
        self.listener.start()

        # 10秒后停止监听并通过主线程显示结果
        threading.Timer(10.0, lambda: self.root.after(0, self.show_result)).start()


if __name__ == "__main__":
    monitor = InputMonitor()
    monitor.start_monitoring()

    # 启动Tkinter主事件循环
    tk.mainloop()
