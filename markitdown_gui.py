import tkinter as tk
from tkinter import filedialog, messagebox
from markitdown import MarkItDown
import os

class MarkItDownGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MarkItDown 转换器")
        self.root.geometry("400x200")
        
        # 设置图标 (需要实际图标文件)
        # self.root.iconbitmap('icon.ico')  # Windows
        # 对于Mac需要特殊处理
        
        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text="MarkItDown 文件转换工具", font=('Arial', 14)).pack(pady=10)
        
        tk.Button(self.root, text="选择文件并转换", command=self.convert_file, 
                 height=2, width=20).pack(pady=20)
        
        tk.Label(self.root, text="支持格式: PDF, Word, Excel, PPT等").pack()
    
    def convert_file(self):
        filepath = filedialog.askopenfilename(
            title="选择要转换的文件",
            filetypes=[
                ("所有支持格式", "*.pdf *.docx *.xlsx *.pptx *.jpg *.png"),
                ("PDF文件", "*.pdf"),
                ("Word文件", "*.docx"),
                ("Excel文件", "*.xlsx"),
                ("图片文件", "*.jpg *.png")
            ]
        )
        
        if not filepath:
            return
            
        try:
            # 初始化转换器
            converter = MarkItDown()
            
            # 执行转换
            result = converter.convert(filepath)
            
            # 生成输出路径 (同目录下同名.md文件)
            output_path = os.path.splitext(filepath)[0] + ".md"
            
            # 保存结果
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result.text_content)
            
            messagebox.showinfo("转换成功", f"文件已转换为:\n{output_path}")
            
        except Exception as e:
            messagebox.showerror("转换失败", f"错误信息:\n{str(e)}")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = MarkItDownGUI()
    app.run()
