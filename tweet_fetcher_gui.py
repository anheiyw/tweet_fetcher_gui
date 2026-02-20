#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
推文内容抓取工具 - 图形界面版本
Tweet Content Fetcher - GUI Version
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import urllib.request
import urllib.error
import json
import ssl
import re
import os
import webbrowser

class TweetFetcherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("推文内容抓取工具 / Tweet Content Fetcher")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # 设置窗口图标（如果有）
        # self.root.iconbitmap('icon.ico')
        
        self.setup_ui()
        
    def setup_ui(self):
        # 主容器
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # 标题
        title_label = ttk.Label(
            main_frame, 
            text="推文内容抓取工具", 
            font=("Microsoft YaHei", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 输入区域
        input_frame = ttk.LabelFrame(main_frame, text="推文链接 / Tweet URL", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        
        self.url_entry = ttk.Entry(input_frame, font=("Microsoft YaHei", 10))
        self.url_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        fetch_button = ttk.Button(
            input_frame, 
            text="抓取 / Fetch", 
            command=self.fetch_tweet,
            width=15
        )
        fetch_button.grid(row=0, column=1)
        
        # 提示文字
        hint_label = ttk.Label(
            input_frame,
            text="提示: 粘贴完整的推文链接，例如 https://x.com/用户名/status/推文ID",
            font=("Microsoft YaHei", 8),
            foreground="gray"
        )
        hint_label.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))
        
        # 结果区域
        result_frame = ttk.LabelFrame(main_frame, text="推文内容 / Tweet Content", padding="10")
        result_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        
        # 文本显示区域
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            wrap=tk.WORD,
            font=("Microsoft YaHei", 10),
            height=20
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置文本标签样式
        self.result_text.tag_configure("title", font=("Microsoft YaHei", 12, "bold"))
        self.result_text.tag_configure("header", font=("Microsoft YaHei", 10, "bold"), foreground="blue")
        self.result_text.tag_configure("url", foreground="blue", underline=True)
        self.result_text.tag_configure("success", foreground="green")
        self.result_text.tag_configure("error", foreground="red")
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Button(
            button_frame, 
            text="保存JSON文件", 
            command=self.save_json,
            width=20
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(
            button_frame, 
            text="保存Markdown文件", 
            command=self.save_markdown,
            width=20
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame, 
            text="在浏览器中打开", 
            command=self.open_in_browser,
            width=20
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame, 
            text="清空 / Clear", 
            command=self.clear,
            width=15
        ).pack(side=tk.RIGHT)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪 / Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # 配置主框架权重
        main_frame.rowconfigure(2, weight=1)
        
        # 绑定回车键
        self.url_entry.bind("<Return>", lambda e: self.fetch_tweet())
        
        # 当前数据存储
        self.current_data = None
        self.current_tweet_id = None
    
    def extract_tweet_id(self, url_or_id):
        """Extract tweet ID from URL or return the ID directly"""
        url_pattern = r'(?:https?://)?(?:www\.)?(?:x\.com|twitter\.com)/\w+/status/(\d+)'
        match = re.search(url_pattern, url_or_id)
        if match:
            return match.group(1)
        
        if url_or_id.isdigit():
            return url_or_id
        
        numbers = re.findall(r'\d+', url_or_id)
        if numbers:
            return numbers[-1]
        
        return url_or_id
    
    def fetch_tweet(self):
        """Fetch tweet data"""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("警告 / Warning", "请输入推文链接 / Please enter a tweet URL")
            return
        
        # Extract tweet ID
        tweet_id = self.extract_tweet_id(url)
        self.status_var.set(f"正在抓取推文: {tweet_id} / Fetching tweet: {tweet_id}")
        self.root.update()
        
        # Fetch using FxTwitter API
        api_url = f"https://api.fxtwitter.com/status/{tweet_id}"
        
        try:
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            with urllib.request.urlopen(api_url, context=ssl_context) as response:
                data = json.loads(response.read().decode('utf-8'))
                self.current_data = data
                self.current_tweet_id = tweet_id
                
                # Display result
                self.display_result(data)
                self.status_var.set(f"成功 / Success - Tweet ID: {tweet_id}")
                
        except Exception as e:
            self.result_text.insert(tk.END, f"\n❌ 错误 / Error: {str(e)}\n", "error")
            self.status_var.set("抓取失败 / Failed")
            messagebox.showerror("错误 / Error", f"抓取失败 / Fetch failed:\n{str(e)}")
    
    def display_result(self, data):
        """Display tweet data in the text area"""
        self.result_text.delete(1.0, tk.END)
        
        if not data or data.get('code') != 200:
            self.result_text.insert(tk.END, "❌ 抓取失败 / Fetch failed\n", "error")
            return
        
        tweet = data.get('tweet', {})
        author = tweet.get('author', {})
        
        # Author info
        author_name = author.get('name', 'Unknown')
        author_username = author.get('screen_name', 'unknown')
        
        self.result_text.insert(tk.END, f"{"推文信息 / Tweet Info":=^50}\n\n", "title")
        self.result_text.insert(tk.END, f"作者 / Author: {author_name} (@{author_username})\n")
        self.result_text.insert(tk.END, f"发布时间 / Posted: {tweet.get('created_at', '')}\n")
        self.result_text.insert(tk.END, f"推文ID / Tweet ID: {tweet.get('id', '')}\n\n")
        
        # Content
        text = tweet.get('text', '')
        if text:
            self.result_text.insert(tk.END, f"内容 / Content:\n", "header")
            self.result_text.insert(tk.END, f"{text}\n\n")
        else:
            self.result_text.insert(tk.END, f"内容 / Content: (无文字内容 / No text content)\n\n")
        
        # Engagement
        self.result_text.insert(tk.END, f"互动数据 / Engagement:\n", "header")
        self.result_text.insert(tk.END, f"  点赞 / Likes: {tweet.get('likes', 0):,}\n")
        self.result_text.insert(tk.END, f"  转发 / Retweets: {tweet.get('retweets', 0):,}\n")
        self.result_text.insert(tk.END, f"  回复 / Replies: {tweet.get('replies', 0):,}\n")
        self.result_text.insert(tk.END, f"  浏览 / Views: {tweet.get('views', 0):,}\n\n")
        
        # Media
        media_list = tweet.get('media', {})
        all_media = media_list.get('all', [])
        
        if all_media:
            self.result_text.insert(tk.END, f"媒体文件 / Media Files:\n", "header")
            for i, media in enumerate(all_media, 1):
                media_type = media.get('type', 'unknown')
                url = media.get('url', '')
                
                if media_type == 'photo':
                    self.result_text.insert(tk.END, f"\n  📷 图片 {i} / Photo {i}:\n")
                elif media_type == 'video':
                    duration = media.get('duration', 0)
                    self.result_text.insert(tk.END, f"\n  🎥 视频 {i} / Video {i} (时长/Duration: {duration:.1f}s):\n")
                
                # Add clickable URL
                self.result_text.insert(tk.END, f"    下载链接 / Download URL: ", "header")
                self.result_text.insert(tk.END, f"{url}\n", "url")
                
                # Alternative formats
                if media_type == 'video':
                    formats = media.get('formats', [])
                    if len(formats) > 1:
                        self.result_text.insert(tk.END, f"    其他格式 / Other formats:\n")
                        for fmt in formats[1:]:  # Skip the first one (already shown)
                            fmt_url = fmt.get('url', '')
                            bitrate = fmt.get('bitrate', 0)
                            container = fmt.get('container', '')
                            self.result_text.insert(tk.END, f"      - {container} ({bitrate/1000:.0f}k)\n", "header")
                            self.result_text.insert(tk.END, f"        {fmt_url}\n", "url")
            
            self.result_text.insert(tk.END, "\n")
        
        # Original URL
        original_url = f"https://x.com/{author_username}/status/{tweet.get('id', '')}"
        self.result_text.insert(tk.END, f"原始链接 / Original URL: ", "header")
        self.result_text.insert(tk.END, f"{original_url}\n", "url")
    
    def save_json(self):
        """Save data as JSON file"""
        if not self.current_data:
            messagebox.showwarning("警告 / Warning", "没有数据可保存 / No data to save")
            return
        
        tweet_id = self.current_tweet_id or "unknown"
        filename = f"tweet_{tweet_id}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.current_data, f, indent=2, ensure_ascii=False)
            messagebox.showinfo("成功 / Success", f"JSON文件已保存 / JSON saved:\n{filename}")
        except Exception as e:
            messagebox.showerror("错误 / Error", f"保存失败 / Save failed:\n{str(e)}")
    
    def save_markdown(self):
        """Save data as Markdown file"""
        if not self.current_data:
            messagebox.showwarning("警告 / Warning", "没有数据可保存 / No data to save")
            return
        
        tweet_id = self.current_tweet_id or "unknown"
        filename = f"tweet_{tweet_id}.md"
        
        # Get content from text widget
        content = self.result_text.get(1.0, tk.END)
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            messagebox.showinfo("成功 / Success", f"Markdown文件已保存 / Markdown saved:\n{filename}")
        except Exception as e:
            messagebox.showerror("错误 / Error", f"保存失败 / Save failed:\n{str(e)}")
    
    def open_in_browser(self):
        """Open tweet in browser"""
        if not self.current_data:
            messagebox.showwarning("警告 / Warning", "没有数据 / No data")
            return
        
        tweet = self.current_data.get('tweet', {})
        url = tweet.get('url', '')
        
        if url:
            webbrowser.open(url)
        else:
            messagebox.showwarning("警告 / Warning", "没有有效的链接 / No valid URL")
    
    def clear(self):
        """Clear all fields"""
        self.url_entry.delete(0, tk.END)
        self.result_text.delete(1.0, tk.END)
        self.current_data = None
        self.current_tweet_id = None
        self.status_var.set("就绪 / Ready")

def main():
    root = tk.Tk()
    app = TweetFetcherGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()