import sys
import os
import tkinter as tk
import customtkinter as ctk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from converter import convert_batch, parse_template
from templates import load_templates, save_templates, add_template, delete_template, CATEGORIES

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class EmailFormatTool:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("邮箱格式转换工具")
        self.root.geometry("1140x800")
        self.root.minsize(960, 640)

        self.templates = load_templates()
        self._filtered_templates = self.templates

        self._build_ui()
        self._bind_shortcuts()

    def _build_ui(self):
        main = ctk.CTkFrame(self.root, fg_color="transparent")
        main.pack(fill=tk.BOTH, expand=True, padx=20, pady=14)

        # === 顶部标题 ===
        header = ctk.CTkFrame(main, fg_color="transparent")
        header.pack(fill=tk.X, pady=(0, 10))
        ctk.CTkLabel(header, text="📧  邮箱格式转换工具",
                      font=ctk.CTkFont(family="Microsoft YaHei UI", size=18, weight="bold"),
                      text_color="#a0a0ff").pack(side=tk.LEFT)
        ctk.CTkLabel(header, text=f"v2.1  ·  {len(self.templates)} 个预置模板",
                      font=ctk.CTkFont(size=11), text_color="#888").pack(side=tk.LEFT, padx=(14, 0))

        # === 模板配置卡片 ===
        tmpl_card = ctk.CTkFrame(main, corner_radius=12)
        tmpl_card.pack(fill=tk.X, pady=(0, 8))
        tmpl_inner = ctk.CTkFrame(tmpl_card, fg_color="transparent")
        tmpl_inner.pack(fill=tk.X, padx=16, pady=12)

        # 分类标签
        cat_frame = ctk.CTkFrame(tmpl_inner, fg_color="transparent")
        cat_frame.pack(fill=tk.X, pady=(0, 10))
        ctk.CTkLabel(cat_frame, text="⚡ 分类",
                      font=ctk.CTkFont(family="Microsoft YaHei UI", size=11, weight="bold"),
                      text_color="#6cb6b2").pack(side=tk.LEFT, padx=(0, 10))
        self.category_var = tk.StringVar(value="全部")
        self._cat_buttons = []
        for cat in CATEGORIES:
            btn = ctk.CTkButton(cat_frame, text=cat, width=70, height=28, corner_radius=14,
                                 font=ctk.CTkFont(family="Microsoft YaHei UI", size=11),
                                 fg_color="#4a4a6a" if cat != "全部" else "#6c5ce7",
                                 hover_color="#5a5a7a",
                                 command=lambda c=cat: self._select_category(c))
            btn.pack(side=tk.LEFT, padx=2)
            self._cat_buttons.append((cat, btn))

        ctk.CTkFrame(tmpl_inner, height=1, fg_color="#404060").pack(fill=tk.X, pady=8)

        # 输入格式
        row1 = ctk.CTkFrame(tmpl_inner, fg_color="transparent")
        row1.pack(fill=tk.X, pady=4)
        ctk.CTkLabel(row1, text="输入格式", width=75,
                      font=ctk.CTkFont(family="Microsoft YaHei UI", size=11, weight="bold"),
                      text_color="#6cb6b2").pack(side=tk.LEFT, padx=(0, 8))
        self.input_template_var = tk.StringVar()
        ctk.CTkEntry(row1, textvariable=self.input_template_var,
                       font=ctk.CTkFont(family="Consolas", size=12), height=34, corner_radius=8,
                       placeholder_text="如 {email}:{password}").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.input_combo_var = tk.StringVar()
        self.input_combo = ctk.CTkComboBox(row1, variable=self.input_combo_var, width=320, height=34,
                                            corner_radius=8, font=ctk.CTkFont(size=10),
                                            dropdown_font=ctk.CTkFont(size=10),
                                            state="readonly", command=self._on_input_template_select)
        self.input_combo.pack(side=tk.LEFT)

        # 输出格式
        row2 = ctk.CTkFrame(tmpl_inner, fg_color="transparent")
        row2.pack(fill=tk.X, pady=4)
        ctk.CTkLabel(row2, text="输出格式", width=75,
                      font=ctk.CTkFont(family="Microsoft YaHei UI", size=11, weight="bold"),
                      text_color="#6cb6b2").pack(side=tk.LEFT, padx=(0, 8))
        self.output_template_var = tk.StringVar()
        ctk.CTkEntry(row2, textvariable=self.output_template_var,
                       font=ctk.CTkFont(family="Consolas", size=12), height=34, corner_radius=8,
                       placeholder_text="如 {email}----{password}").pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.output_combo_var = tk.StringVar()
        self.output_combo = ctk.CTkComboBox(row2, variable=self.output_combo_var, width=320, height=34,
                                             corner_radius=8, font=ctk.CTkFont(size=10),
                                             dropdown_font=ctk.CTkFont(size=10),
                                             state="readonly", command=self._on_output_template_select)
        self.output_combo.pack(side=tk.LEFT)

        self._refresh_combos()

        # 选项行
        opts_row = ctk.CTkFrame(tmpl_inner, fg_color="transparent")
        opts_row.pack(fill=tk.X, pady=(8, 2))
        self.remove_empty_var = tk.BooleanVar(value=True)
        self.remove_dup_var = tk.BooleanVar(value=False)
        ctk.CTkCheckBox(opts_row, text="去除空行", variable=self.remove_empty_var,
                          font=ctk.CTkFont(size=11), corner_radius=4,
                          checkbox_width=20, checkbox_height=20).pack(side=tk.LEFT, padx=(0, 16))
        ctk.CTkCheckBox(opts_row, text="去除重复", variable=self.remove_dup_var,
                          font=ctk.CTkFont(size=11), corner_radius=4,
                          checkbox_width=20, checkbox_height=20).pack(side=tk.LEFT, padx=(0, 20))
        ctk.CTkButton(opts_row, text="💾 保存模板", width=100, height=28, corner_radius=6,
                        font=ctk.CTkFont(size=11), fg_color="#3a3a5a", hover_color="#4a4a7a",
                        command=self._save_as_template).pack(side=tk.RIGHT, padx=3)
        ctk.CTkButton(opts_row, text="📋 管理模板", width=100, height=28, corner_radius=6,
                        font=ctk.CTkFont(size=11), fg_color="#3a3a5a", hover_color="#4a4a7a",
                        command=self._manage_templates).pack(side=tk.RIGHT, padx=3)

        ctk.CTkLabel(tmpl_inner,
                      text="💡 模板用 {字段名} 表示变量，如: {email}:{password}:{client_id}:{refresh_token}",
                      font=ctk.CTkFont(size=10), text_color="#666").pack(anchor=tk.W, pady=(6, 0))

        # === 操作按钮栏 ===
        btn_bar = ctk.CTkFrame(main, fg_color="transparent")
        btn_bar.pack(fill=tk.X, pady=8)
        ctk.CTkButton(btn_bar, text="▶  转  换  (Ctrl+Enter)", width=200, height=38, corner_radius=10,
                        font=ctk.CTkFont(family="Microsoft YaHei UI", size=13, weight="bold"),
                        fg_color="#6c5ce7", hover_color="#7f6ef0",
                        command=self._do_convert).pack(side=tk.LEFT, padx=(0, 10))
        for txt, cmd in [("📋 复制", self._copy_result), ("🔄 互换", self._swap_templates), ("🗑 清空", self._clear_all)]:
            ctk.CTkButton(btn_bar, text=txt, width=80, height=34, corner_radius=8,
                            font=ctk.CTkFont(size=11), fg_color="#3a3a5a", hover_color="#4a4a7a",
                            command=cmd).pack(side=tk.LEFT, padx=(0, 6))

        # === 输入输出文本区 ===
        text_frame = ctk.CTkFrame(main, fg_color="transparent")
        text_frame.pack(fill=tk.BOTH, expand=True)
        text_frame.columnconfigure(0, weight=1)
        text_frame.columnconfigure(1, weight=0)
        text_frame.columnconfigure(2, weight=1)
        text_frame.rowconfigure(1, weight=1)

        # 输入标题
        in_hdr = ctk.CTkFrame(text_frame, fg_color="transparent")
        in_hdr.grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=(0, 4))
        ctk.CTkLabel(in_hdr, text="📥 输入数据",
                      font=ctk.CTkFont(size=11, weight="bold"), text_color="#8888cc").pack(side=tk.LEFT)
        self.input_count_var = tk.StringVar(value="0 行")
        ctk.CTkLabel(in_hdr, textvariable=self.input_count_var,
                      font=ctk.CTkFont(family="Consolas", size=10), text_color="#666").pack(side=tk.RIGHT)
        ctk.CTkButton(in_hdr, text="📎粘贴", width=60, height=24, corner_radius=6,
                        font=ctk.CTkFont(size=10), fg_color="#3a3a5a", hover_color="#5a5a7a",
                        command=self._paste_from_clipboard).pack(side=tk.RIGHT, padx=(0, 8))

        # 箭头
        arrow = ctk.CTkFrame(text_frame, fg_color="transparent", width=30)
        arrow.grid(row=0, column=1, rowspan=2, sticky="ns", padx=4)
        arrow.grid_propagate(False)
        ctk.CTkLabel(arrow, text="→", font=ctk.CTkFont(size=16), text_color="#555").pack(expand=True)

        # 输出标题
        out_hdr = ctk.CTkFrame(text_frame, fg_color="transparent")
        out_hdr.grid(row=0, column=2, sticky="ew", padx=(6, 0), pady=(0, 4))
        ctk.CTkLabel(out_hdr, text="📤 输出结果",
                      font=ctk.CTkFont(size=11, weight="bold"), text_color="#6cb6b2").pack(side=tk.LEFT)
        self.output_count_var = tk.StringVar(value="0 行")
        ctk.CTkLabel(out_hdr, textvariable=self.output_count_var,
                      font=ctk.CTkFont(family="Consolas", size=10), text_color="#666").pack(side=tk.RIGHT)

        # 文本框
        self.input_text = ctk.CTkTextbox(text_frame, corner_radius=10,
                                           font=ctk.CTkFont(family="Consolas", size=11), wrap="none")
        self.input_text.grid(row=1, column=0, sticky="nsew", padx=(0, 6))
        self.input_text.bind("<KeyRelease>", self._update_input_count)

        self.output_text = ctk.CTkTextbox(text_frame, corner_radius=10,
                                            font=ctk.CTkFont(family="Consolas", size=11),
                                            wrap="none", state="disabled", text_color="#7ec8a8")
        self.output_text.grid(row=1, column=2, sticky="nsew", padx=(6, 0))

        # === 状态栏 ===
        status_frame = ctk.CTkFrame(main, height=32, corner_radius=8, fg_color="#2a2a40")
        status_frame.pack(fill=tk.X, pady=(8, 0))
        self.status_var = tk.StringVar(value=f"✅ 就绪  ·  共 {len(self.templates)} 个预置模板")
        ctk.CTkLabel(status_frame, textvariable=self.status_var,
                      font=ctk.CTkFont(family="Consolas", size=10), text_color="#7ec8a8").pack(side=tk.LEFT, padx=12, pady=6)

    # === 事件处理 ===

    def _select_category(self, cat):
        self.category_var.set(cat)
        for c, btn in self._cat_buttons:
            btn.configure(fg_color="#6c5ce7" if c == cat else "#4a4a6a")
        self._refresh_combos()

    def _bind_shortcuts(self):
        self.root.bind("<Control-Return>", lambda e: self._do_convert())
        self.root.bind("<Control-Shift-C>", lambda e: self._copy_result())
        self.root.bind("<Control-Shift-X>", lambda e: self._swap_templates())
        self.root.bind("<Control-Delete>", lambda e: self._clear_all())

    def _update_input_count(self, event=None):
        text = self.input_text.get("1.0", tk.END).strip()
        lines = len(text.split("\n")) if text else 0
        self.input_count_var.set(f"{lines} 行")

    def _refresh_combos(self):
        cat = self.category_var.get()
        if cat == "全部":
            filtered = self.templates
        else:
            filtered = [t for t in self.templates if t.get("category", "") == cat]
        self._filtered_templates = filtered
        names = [t["name"] for t in filtered]
        self.input_combo.configure(values=names)
        self.output_combo.configure(values=names)

    def _on_input_template_select(self, choice):
        for t in self._filtered_templates:
            if t["name"] == choice:
                self.input_template_var.set(t["template"])
                break

    def _on_output_template_select(self, choice):
        for t in self._filtered_templates:
            if t["name"] == choice:
                self.output_template_var.set(t["template"])
                break

    def _save_as_template(self):
        tmpl = self.input_template_var.get().strip() or self.output_template_var.get().strip()
        if not tmpl:
            from tkinter import messagebox
            messagebox.showwarning("提示", "请先输入格式模板")
            return
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("保存模板")
        dialog.geometry("420x200")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.after(100, dialog.lift)

        ctk.CTkLabel(dialog, text="保存自定义模板",
                      font=ctk.CTkFont(size=14, weight="bold"), text_color="#8b7ec8").pack(pady=(20, 6))
        ctk.CTkLabel(dialog, text=f"模板: {tmpl}",
                      font=ctk.CTkFont(family="Consolas", size=11), text_color="#888").pack(pady=(0, 12))
        name_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        name_frame.pack(pady=4)
        ctk.CTkLabel(name_frame, text="名称:", font=ctk.CTkFont(size=11)).pack(side=tk.LEFT, padx=(0, 8))
        name_entry = ctk.CTkEntry(name_frame, width=250, height=32, corner_radius=8, font=ctk.CTkFont(size=11))
        name_entry.pack(side=tk.LEFT)
        name_entry.focus()

        def save():
            name = name_entry.get().strip()
            if not name:
                return
            self.templates = add_template(name, tmpl)
            self._refresh_combos()
            dialog.destroy()
            self.status_var.set(f"✅ 模板 '{name}' 已保存")
        ctk.CTkButton(dialog, text="保存", width=120, height=34, corner_radius=8,
                        font=ctk.CTkFont(size=12, weight="bold"), command=save).pack(pady=14)

    def _manage_templates(self):
        dialog = ctk.CTkToplevel(self.root)
        dialog.title("管理模板")
        dialog.geometry("650x520")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.after(100, dialog.lift)

        ctk.CTkLabel(dialog, text="📋 模板管理",
                      font=ctk.CTkFont(size=16, weight="bold"), text_color="#8b7ec8").pack(pady=(14, 10))
        list_frame = ctk.CTkFrame(dialog, corner_radius=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 8))
        listbox = tk.Listbox(list_frame, bg="#2a2a3e", fg="#c8c8d8",
                              selectbackground="#6c5ce7", selectforeground="#fff",
                              font=("Consolas", 10), relief=tk.FLAT, bd=8,
                              activestyle="none", highlightthickness=0)
        listbox.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

        def refresh():
            listbox.delete(0, tk.END)
            for t in self.templates:
                cat = t.get("category", "自定义")
                listbox.insert(tk.END, f"[{cat}]  {t['name']}  →  {t['template']}")
        refresh()

        def delete():
            sel = listbox.curselection()
            if sel:
                self.templates = delete_template(sel[0])
                self._refresh_combos()
                refresh()

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(fill=tk.X, padx=14, pady=(0, 14))
        ctk.CTkButton(btn_frame, text="🗑 删除选中", width=120, height=32, corner_radius=8,
                        fg_color="#d48080", hover_color="#e09090", command=delete).pack(side=tk.LEFT)
        ctk.CTkButton(btn_frame, text="关闭", width=80, height=32, corner_radius=8,
                        fg_color="#4a4a6a", hover_color="#5a5a7a", command=dialog.destroy).pack(side=tk.RIGHT)

    def _do_convert(self):
        from tkinter import messagebox
        input_tmpl = self.input_template_var.get().strip()
        output_tmpl = self.output_template_var.get().strip()
        if not input_tmpl:
            messagebox.showwarning("提示", "请设置输入格式模板")
            return
        if not output_tmpl:
            messagebox.showwarning("提示", "请设置输出格式模板")
            return
        data = self.input_text.get("1.0", tk.END).strip()
        if not data:
            messagebox.showwarning("提示", "请输入数据")
            return
        try:
            result, success, failed = convert_batch(
                data, input_tmpl, output_tmpl,
                remove_empty=self.remove_empty_var.get(),
                remove_duplicates=self.remove_dup_var.get(),
            )
        except ValueError as e:
            messagebox.showerror("格式错误", str(e))
            return
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", result)
        self.output_text.configure(state="disabled")
        out_lines = len(result.split("\n")) if result.strip() else 0
        self.output_count_var.set(f"{out_lines} 行")
        self.status_var.set(f"✅ 转换完成：成功 {success} 行，失败 {failed} 行")

    def _copy_result(self):
        self.root.clipboard_clear()
        result = self.output_text.get("1.0", tk.END).strip()
        if result:
            self.root.clipboard_append(result)
            self.status_var.set("✅ 已复制到剪贴板")
        else:
            self.status_var.set("⚠ 输出为空")

    def _clear_all(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.configure(state="disabled")
        self.input_count_var.set("0 行")
        self.output_count_var.set("0 行")
        self.status_var.set("🗑 已清空")

    def _swap_templates(self):
        inp = self.input_template_var.get()
        out = self.output_template_var.get()
        self.input_template_var.set(out)
        self.output_template_var.set(inp)
        self.status_var.set("🔄 已互换")

    def _paste_from_clipboard(self):
        try:
            text = self.root.clipboard_get()
            if text:
                self.input_text.delete("1.0", tk.END)
                self.input_text.insert("1.0", text)
                self._update_input_count()
                self.status_var.set("📎 已粘贴")
        except tk.TclError:
            self.status_var.set("⚠ 剪贴板为空")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = EmailFormatTool()
    app.run()
