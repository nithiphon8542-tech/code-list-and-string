"""
=====================================================================
 สื่อการเรียนรู้และทดลอง Python: List และ String
 ทำงานด้วย GUI (tkinter) - ไม่ต้องติดตั้งไลบรารีเพิ่มเติม
 รันด้วยคำสั่ง:  python list_string_learning.py
=====================================================================
"""

import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------------------------------------------------------------
#  ชุดสี / ธีมของโปรแกรม (โทนสีมืด ดูทันสมัย)
# ---------------------------------------------------------------------------
BG_MAIN      = "#1e1e2e"
BG_PANEL     = "#282a3a"
BG_CODE      = "#11121a"
BG_OUTPUT    = "#0f1a14"
ACCENT       = "#8b5cf6"     # ม่วง
ACCENT2      = "#06b6d4"     # ฟ้า
SUCCESS      = "#4ade80"     # เขียว
WARNING      = "#fbbf24"     # เหลือง
TEXT_MAIN    = "#f1f5f9"
TEXT_SUB     = "#94a3b8"
FONT_TH      = "Tahoma"
FONT_CODE    = "Consolas"


# ---------------------------------------------------------------------------
#  ฟังก์ชันสาธิต (ตัวอย่าง) สำหรับหัวข้อ LIST  (5 ตัวอย่าง)
# ---------------------------------------------------------------------------
def list_demo_1():
    ผลไม้ = ["แอปเปิ้ล", "กล้วย", "ส้ม", "มะม่วง", "องุ่น"]
    out = []
    out.append(f"ผลไม้ = {ผลไม้}")
    out.append(f"ผลไม้[0]  -> {ผลไม้[0]}   (สมาชิกตัวแรก)")
    out.append(f"ผลไม้[2]  -> {ผลไม้[2]}   (สมาชิกลำดับที่ 3)")
    out.append(f"ผลไม้[-1] -> {ผลไม้[-1]}  (สมาชิกตัวสุดท้าย)")
    out.append(f"len(ผลไม้) -> {len(ผลไม้)}  (จำนวนสมาชิกทั้งหมด)")
    return "\n".join(out)


def list_demo_2():
    ตัวเลข = [10, 20, 30]
    out = [f"ตัวเลข เริ่มต้น = {ตัวเลข}"]
    ตัวเลข.append(40)
    out.append(f"หลัง append(40)      -> {ตัวเลข}")
    ตัวเลข.insert(1, 15)
    out.append(f"หลัง insert(1, 15)   -> {ตัวเลข}")
    ตัวเลข.extend([50, 60])
    out.append(f"หลัง extend([50,60]) -> {ตัวเลข}")
    return "\n".join(out)


def list_demo_3():
    สัตว์ = ["หมา", "แมว", "นก", "ปลา", "หมา"]
    out = [f"สัตว์ เริ่มต้น = {สัตว์}"]
    สัตว์.remove("หมา")
    out.append(f"หลัง remove('หมา')  -> {สัตว์}  (ลบตัวแรกที่เจอ)")
    ตัวที่ถูกลบ = สัตว์.pop()
    out.append(f"หลัง pop()          -> {สัตว์}  (ลบ '{ตัวที่ถูกลบ}' ตัวท้าย)")
    ตัวที่ถูกลบ2 = สัตว์.pop(0)
    out.append(f"หลัง pop(0)         -> {สัตว์}  (ลบ '{ตัวที่ถูกลบ2}' ตัวแรก)")
    del สัตว์[0]
    out.append(f"หลัง del สัตว์[0]    -> {สัตว์}")
    return "\n".join(out)


def list_demo_4():
    คะแนน = [88, 45, 90, 67, 100, 23]
    out = [f"คะแนน เริ่มต้น = {คะแนน}"]
    คะแนน_เรียง = sorted(คะแนน)
    out.append(f"sorted(คะแนน)          -> {คะแนน_เรียง}  (เรียงน้อยไปมาก)")
    คะแนน_เรียงลง = sorted(คะแนน, reverse=True)
    out.append(f"sorted(..,reverse=True) -> {คะแนน_เรียงลง}  (เรียงมากไปน้อย)")
    คะแนน.sort()
    out.append(f"หลัง คะแนน.sort()       -> {คะแนน}  (เรียงแล้วแทนที่ของเดิม)")
    out.append(f"max={max(คะแนน)}, min={min(คะแนน)}, sum={sum(คะแนน)}")
    return "\n".join(out)


def list_demo_5():
    เลข = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    out = [f"เลข = {เลข}"]
    out.append(f"เลข[2:5]   -> {เลข[2:5]}   (index 2 ถึงก่อน 5)")
    out.append(f"เลข[:4]    -> {เลข[:4]}    (ตั้งแต่ต้นถึงก่อน index 4)")
    out.append(f"เลข[6:]    -> {เลข[6:]}    (ตั้งแต่ index 6 ถึงท้าย)")
    out.append(f"เลข[::2]   -> {เลข[::2]}   (เว้นระยะ 2)")
    out.append(f"เลข[::-1]  -> {เลข[::-1]}  (กลับลำดับ)")
    return "\n".join(out)


# ---------------------------------------------------------------------------
#  ฟังก์ชันสาธิต (ตัวอย่าง) สำหรับหัวข้อ STRING  (5 ตัวอย่าง)
# ---------------------------------------------------------------------------
def str_demo_1():
    ข้อความ = "Python สนุกจัง"
    out = [f'ข้อความ = "{ข้อความ}"']
    out.append(f"ข้อความ[0]    -> '{ข้อความ[0]}'   (ตัวอักษรแรก)")
    out.append(f"ข้อความ[-1]   -> '{ข้อความ[-1]}'   (ตัวอักษรสุดท้าย)")
    out.append(f"ข้อความ[0:6]  -> '{ข้อความ[0:6]}' (ตัดตั้งแต่ 0 ถึงก่อน 6)")
    out.append(f"len(ข้อความ)  -> {len(ข้อความ)} (จำนวนตัวอักษรทั้งหมด)")
    return "\n".join(out)


def str_demo_2():
    ข้อความ = "  Hello Python World  "
    out = [f'ข้อความ = "{ข้อความ}"']
    out.append(f"upper()  -> '{ข้อความ.upper()}'")
    out.append(f"lower()  -> '{ข้อความ.lower()}'")
    out.append(f"title()  -> '{ข้อความ.title()}'")
    out.append(f"strip()  -> '{ข้อความ.strip()}'  (ตัดช่องว่างหน้า-หลัง)")
    return "\n".join(out)


def str_demo_3():
    ประโยค = "ฉัน รัก การ เขียน โปรแกรม"
    out = [f'ประโยค = "{ประโยค}"']
    คำ = ประโยค.split(" ")
    out.append(f"split(' ')  -> {คำ}  (แยกเป็น list ของคำ)")
    รวมใหม่ = "-".join(คำ)
    out.append(f"'-'.join(คำ) -> '{รวมใหม่}'  (รวมคำด้วยเครื่องหมาย -)")
    csv = "แอปเปิ้ล,กล้วย,ส้ม"
    out.append(f'\ncsv = "{csv}"')
    out.append(f"csv.split(',') -> {csv.split(',')}")
    return "\n".join(out)


def str_demo_4():
    ข้อความ = "ฉันชอบกินแอปเปิ้ล แอปเปิ้ลอร่อยมาก"
    out = [f'ข้อความ = "{ข้อความ}"']
    ใหม่ = ข้อความ.replace("แอปเปิ้ล", "ส้ม")
    out.append(f"replace('แอปเปิ้ล','ส้ม') -> '{ใหม่}'")
    ตำแหน่ง = ข้อความ.find("แอปเปิ้ล")
    out.append(f"find('แอปเปิ้ล')  -> ตำแหน่ง index {ตำแหน่ง}")
    จำนวน = ข้อความ.count("แอปเปิ้ล")
    out.append(f"count('แอปเปิ้ล') -> พบ {จำนวน} ครั้ง")
    out.append(f"'แมว' in ข้อความ  -> {'แมว' in ข้อความ}")
    return "\n".join(out)


def str_demo_5():
    ชื่อ = "สมชาย"
    อายุ = 20
    คะแนน = 88.5
    out = []
    out.append('รูปแบบเดิม (concatenation):')
    out.append('  "ชื่อ " + ชื่อ + " อายุ " + str(อายุ) + " ปี"')
    out.append("  -> " + "ชื่อ " + ชื่อ + " อายุ " + str(อายุ) + " ปี")
    out.append("")
    out.append("รูปแบบ f-string (แนะนำ):")
    out.append(f'  f"ชื่อ {{ชื่อ}} อายุ {{อายุ}} ปี คะแนน {{คะแนน:.1f}}"')
    out.append(f"  -> ชื่อ {ชื่อ} อายุ {อายุ} ปี คะแนน {คะแนน:.1f}")
    return "\n".join(out)


# ---------------------------------------------------------------------------
#  ข้อมูลตัวอย่างทั้งหมด: (ชื่อหัวข้อย่อย, คำอธิบาย, โค้ดที่แสดง, ฟังก์ชันรัน)
# ---------------------------------------------------------------------------
LIST_EXAMPLES = [
    ("1. การเข้าถึงสมาชิกใน List (Indexing)",
     "List ใน Python เก็บข้อมูลหลายค่าไว้ในตัวแปรเดียว เข้าถึงสมาชิก\n"
     "ได้ด้วย index โดยเริ่มนับจาก 0 และใช้ index ติดลบนับจากท้ายได้",
     'ผลไม้ = ["แอปเปิ้ล", "กล้วย", "ส้ม", "มะม่วง", "องุ่น"]\n'
     'print(ผลไม้[0])    # สมาชิกแรก\n'
     'print(ผลไม้[2])    # สมาชิกลำดับ 3\n'
     'print(ผลไม้[-1])   # สมาชิกสุดท้าย\n'
     'print(len(ผลไม้))  # จำนวนสมาชิก',
     list_demo_1),

    ("2. การเพิ่มสมาชิก (append / insert / extend)",
     "สามารถเพิ่มสมาชิกเข้าไปใน List ได้หลายวิธี:\n"
     "append() เพิ่มท้าย, insert() แทรกตำแหน่ง, extend() เพิ่มหลายค่า",
     'ตัวเลข = [10, 20, 30]\n'
     'ตัวเลข.append(40)          # เพิ่มท้าย list\n'
     'ตัวเลข.insert(1, 15)       # แทรกที่ index 1\n'
     'ตัวเลข.extend([50, 60])    # เพิ่มหลายค่าต่อท้าย',
     list_demo_2),

    ("3. การลบสมาชิก (remove / pop / del)",
     "remove() ลบตามค่า, pop() ลบตาม index (คืนค่าที่ลบ),\n"
     "del ลบตามตำแหน่ง โดยไม่คืนค่ากลับมา",
     'สัตว์ = ["หมา", "แมว", "นก", "ปลา", "หมา"]\n'
     'สัตว์.remove("หมา")   # ลบ "หมา" ตัวแรกที่เจอ\n'
     'ตัวที่ถูกลบ = สัตว์.pop()   # ลบตัวท้ายสุด\n'
     'ตัวที่ถูกลบ2 = สัตว์.pop(0) # ลบตัวแรก\n'
     'del สัตว์[0]           # ลบตามตำแหน่ง',
     list_demo_3),

    ("4. การเรียงลำดับ (sort / sorted / reverse)",
     "sorted() คืนค่า list ใหม่ที่เรียงแล้ว (ของเดิมไม่เปลี่ยน)\n"
     "ส่วน .sort() จะเรียงแล้วแทนที่ list เดิมทันที",
     'คะแนน = [88, 45, 90, 67, 100, 23]\n'
     'sorted(คะแนน)                 # เรียงน้อย->มาก (list ใหม่)\n'
     'sorted(คะแนน, reverse=True)   # เรียงมาก->น้อย\n'
     'คะแนน.sort()                  # เรียงแล้วแทนที่ของเดิม\n'
     'max(คะแนน), min(คะแนน), sum(คะแนน)',
     list_demo_4),

    ("5. การตัด List (Slicing)",
     "Slicing ใช้รูปแบบ list[เริ่ม:สิ้นสุด:ระยะห่าง]\n"
     "เพื่อดึงข้อมูลบางส่วนหรือกลับลำดับของ List",
     'เลข = [0,1,2,3,4,5,6,7,8,9]\n'
     'เลข[2:5]    # index 2 ถึงก่อน index 5\n'
     'เลข[:4]     # ตั้งแต่ต้นถึงก่อน index 4\n'
     'เลข[6:]     # ตั้งแต่ index 6 ถึงท้าย\n'
     'เลข[::2]    # เว้นระยะ 2 ตัว\n'
     'เลข[::-1]   # กลับลำดับ list',
     list_demo_5),
]

STRING_EXAMPLES = [
    ("1. การเข้าถึงตัวอักษร (Indexing / Slicing)",
     "String คือลำดับของตัวอักษร เข้าถึงตัวอักษรแต่ละตัวหรือ\n"
     "ตัดข้อความบางส่วนได้เหมือนกับ List",
     'ข้อความ = "Python สนุกจัง"\n'
     'print(ข้อความ[0])     # ตัวอักษรแรก\n'
     'print(ข้อความ[-1])    # ตัวอักษรสุดท้าย\n'
     'print(ข้อความ[0:6])   # ตัดข้อความ index 0 ถึงก่อน 6\n'
     'print(len(ข้อความ))   # จำนวนตัวอักษร',
     str_demo_1),

    ("2. เปลี่ยนรูปแบบตัวอักษร (upper/lower/title/strip)",
     "เมธอดเหล่านี้ช่วยจัดรูปแบบข้อความ เช่น ตัวพิมพ์ใหญ่-เล็ก\n"
     "หรือตัดช่องว่างที่ไม่ต้องการหน้า-หลังข้อความ",
     'ข้อความ = "  Hello Python World  "\n'
     'ข้อความ.upper()   # ตัวพิมพ์ใหญ่ทั้งหมด\n'
     'ข้อความ.lower()   # ตัวพิมพ์เล็กทั้งหมด\n'
     'ข้อความ.title()   # ขึ้นต้นคำด้วยตัวใหญ่\n'
     'ข้อความ.strip()   # ตัดช่องว่างหน้า-หลัง',
     str_demo_2),

    ("3. การแยก/รวมข้อความ (split / join)",
     "split() แยกข้อความเป็น List ตามตัวคั่นที่กำหนด\n"
     "join() รวม List ของข้อความกลับเป็นข้อความเดียว",
     'ประโยค = "ฉัน รัก การ เขียน โปรแกรม"\n'
     'คำ = ประโยค.split(" ")     # แยกด้วยช่องว่าง -> ได้ list\n'
     'รวมใหม่ = "-".join(คำ)     # รวมกลับด้วยเครื่องหมาย -\n\n'
     'csv = "แอปเปิ้ล,กล้วย,ส้ม"\n'
     'csv.split(",")            # แยกด้วยจุลภาค',
     str_demo_3),

    ("4. ค้นหา/แทนที่ข้อความ (replace/find/count/in)",
     "เมธอดกลุ่มนี้ช่วยค้นหา นับจำนวน หรือแทนที่ข้อความย่อย\n"
     "ภายในข้อความหลักได้อย่างสะดวก",
     'ข้อความ = "ฉันชอบกินแอปเปิ้ล แอปเปิ้ลอร่อยมาก"\n'
     'ข้อความ.replace("แอปเปิ้ล", "ส้ม")  # แทนที่คำ\n'
     'ข้อความ.find("แอปเปิ้ล")            # หาตำแหน่งที่เจอครั้งแรก\n'
     'ข้อความ.count("แอปเปิ้ล")           # นับจำนวนครั้งที่พบ\n'
     '"แมว" in ข้อความ                    # ตรวจสอบว่ามีคำนี้ไหม',
     str_demo_4),

    ("5. การจัดรูปแบบข้อความ (f-string)",
     "f-string เป็นวิธีที่ทันสมัยและอ่านง่ายที่สุดในการแทรกค่าตัวแปร\n"
     "ลงในข้อความ โดยใส่ตัวแปรไว้ในเครื่องหมายปีกกา { }",
     'ชื่อ = "สมชาย"\n'
     'อายุ = 20\n'
     'คะแนน = 88.5\n\n'
     'ข้อความ = f"ชื่อ {ชื่อ} อายุ {อายุ} ปี คะแนน {คะแนน:.1f}"\n'
     'print(ข้อความ)',
     str_demo_5),
]


# ---------------------------------------------------------------------------
#  ส่วน GUI หลัก
# ---------------------------------------------------------------------------
class TopicTab(ttk.Frame):
    """แท็บสำหรับหัวข้อหนึ่ง (List หรือ String) ที่มี 5 ตัวอย่าง"""

    def __init__(self, parent, topic_name, examples, accent_color):
        super().__init__(parent, style="Panel.TFrame")
        self.examples = examples
        self.accent_color = accent_color
        self.current_index = 0

        self._build_ui(topic_name)
        self._show_example(0)

    def _build_ui(self, topic_name):
        # --- ซ้าย: รายการตัวอย่าง ---
        left = tk.Frame(self, bg=BG_PANEL, width=260)
        left.pack(side="left", fill="y", padx=(0, 10))
        left.pack_propagate(False)

        tk.Label(
            left, text=f"หัวข้อ: {topic_name}", bg=BG_PANEL, fg=self.accent_color,
            font=(FONT_TH, 13, "bold"), anchor="w", justify="left", wraplength=240
        ).pack(fill="x", padx=12, pady=(14, 10))

        self.listbox = tk.Listbox(
            left, bg=BG_CODE, fg=TEXT_MAIN, selectbackground=self.accent_color,
            selectforeground="#111111", font=(FONT_TH, 11), bd=0, highlightthickness=0,
            activestyle="none"
        )
        self.listbox.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        for i, ex in enumerate(self.examples):
            self.listbox.insert("end", "  " + ex[0])
        self.listbox.bind("<<ListboxSelect>>", self._on_select)

        # --- ขวา: รายละเอียด / โค้ด / ผลลัพธ์ ---
        right = tk.Frame(self, bg=BG_MAIN)
        right.pack(side="left", fill="both", expand=True)

        self.title_lbl = tk.Label(
            right, text="", bg=BG_MAIN, fg=TEXT_MAIN, font=(FONT_TH, 16, "bold"),
            anchor="w"
        )
        self.title_lbl.pack(fill="x", pady=(4, 4))

        self.desc_lbl = tk.Label(
            right, text="", bg=BG_MAIN, fg=TEXT_SUB, font=(FONT_TH, 11),
            anchor="w", justify="left", wraplength=680
        )
        self.desc_lbl.pack(fill="x", pady=(0, 10))

        tk.Label(right, text="โค้ดตัวอย่าง", bg=BG_MAIN, fg=self.accent_color,
                 font=(FONT_TH, 11, "bold"), anchor="w").pack(fill="x")

        self.code_box = tk.Text(
            right, height=9, bg=BG_CODE, fg="#e2e8f0", insertbackground="#ffffff",
            font=(FONT_CODE, 11), bd=0, highlightthickness=1,
            highlightbackground="#33354a", padx=12, pady=10, wrap="none"
        )
        self.code_box.pack(fill="x", pady=(4, 10))
        self.code_box.config(state="disabled")

        btn_frame = tk.Frame(right, bg=BG_MAIN)
        btn_frame.pack(fill="x", pady=(0, 10))

        self.run_btn = tk.Button(
            btn_frame, text="▶  รันโค้ดตัวอย่างนี้", command=self._run_current,
            bg=self.accent_color, fg="#111111", activebackground="#ffffff",
            font=(FONT_TH, 11, "bold"), bd=0, padx=18, pady=8, cursor="hand2"
        )
        self.run_btn.pack(side="left")

        clear_btn = tk.Button(
            btn_frame, text="ล้างผลลัพธ์", command=self._clear_output,
            bg="#3f4155", fg=TEXT_MAIN, activebackground="#55576e",
            font=(FONT_TH, 10), bd=0, padx=14, pady=8, cursor="hand2"
        )
        clear_btn.pack(side="left", padx=(10, 0))

        tk.Label(right, text="ผลลัพธ์การรัน (Output)", bg=BG_MAIN, fg=SUCCESS,
                 font=(FONT_TH, 11, "bold"), anchor="w").pack(fill="x")

        self.output_box = tk.Text(
            right, height=9, bg=BG_OUTPUT, fg=SUCCESS, insertbackground=SUCCESS,
            font=(FONT_CODE, 11), bd=0, highlightthickness=1,
            highlightbackground="#264a33", padx=12, pady=10, wrap="word"
        )
        self.output_box.pack(fill="both", expand=True, pady=(4, 0))
        self.output_box.config(state="disabled")

        self.listbox.selection_set(0)

    def _on_select(self, event):
        sel = self.listbox.curselection()
        if sel:
            self._show_example(sel[0])

    def _show_example(self, index):
        self.current_index = index
        title, desc, code, _func = self.examples[index]
        self.title_lbl.config(text=title)
        self.desc_lbl.config(text=desc)

        self.code_box.config(state="normal")
        self.code_box.delete("1.0", "end")
        self.code_box.insert("1.0", code)
        self.code_box.config(state="disabled")

        self._clear_output()

    def _run_current(self):
        _title, _desc, _code, func = self.examples[self.current_index]
        try:
            result = func()
        except Exception as e:
            messagebox.showerror("เกิดข้อผิดพลาด", str(e))
            return

        self.output_box.config(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", result)
        self.output_box.config(state="disabled")

    def _clear_output(self):
        self.output_box.config(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", "-- ยังไม่ได้รัน กด \"รันโค้ดตัวอย่างนี้\" เพื่อดูผลลัพธ์ --")
        self.output_box.config(state="disabled")


class PlaygroundTab(ttk.Frame):
    """แท็บทดลองอิสระ: ให้ผู้ใช้พิมพ์โค้ด Python (List/String) แล้วรันดูผลลัพธ์เอง"""

    def __init__(self, parent):
        super().__init__(parent, style="Panel.TFrame")
        self._build_ui()

    def _build_ui(self):
        tk.Label(
            self, text="🧪 ทดลองเขียนโค้ดของคุณเอง", bg=BG_MAIN, fg=ACCENT2,
            font=(FONT_TH, 15, "bold"), anchor="w"
        ).pack(fill="x", padx=16, pady=(14, 4))

        tk.Label(
            self, text="พิมพ์โค้ด Python เกี่ยวกับ List หรือ String ด้านล่าง แล้วกด \"รันโค้ด\"\n"
                       "เคล็ดลับ: ใช้ print(...) เพื่อแสดงผลลัพธ์ที่ต้องการดู",
            bg=BG_MAIN, fg=TEXT_SUB, font=(FONT_TH, 10), justify="left", anchor="w"
        ).pack(fill="x", padx=16, pady=(0, 10))

        self.code_input = tk.Text(
            self, height=12, bg=BG_CODE, fg="#e2e8f0", insertbackground="#ffffff",
            font=(FONT_CODE, 11), bd=0, highlightthickness=1,
            highlightbackground="#33354a", padx=12, pady=10
        )
        self.code_input.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        self.code_input.insert(
            "1.0",
            'ผลไม้ = ["แอปเปิ้ล", "กล้วย", "ส้ม"]\n'
            'ผลไม้.append("มะม่วง")\n'
            'print("ผลไม้ทั้งหมด:", ผลไม้)\n'
            'print("จำนวน:", len(ผลไม้))\n'
        )

        btn_frame = tk.Frame(self, bg=BG_MAIN)
        btn_frame.pack(fill="x", padx=16, pady=(0, 10))

        tk.Button(
            btn_frame, text="▶  รันโค้ด", command=self._run_code,
            bg=ACCENT2, fg="#111111", font=(FONT_TH, 11, "bold"),
            bd=0, padx=18, pady=8, cursor="hand2"
        ).pack(side="left")

        tk.Button(
            btn_frame, text="ล้างผลลัพธ์", command=self._clear_output,
            bg="#3f4155", fg=TEXT_MAIN, font=(FONT_TH, 10),
            bd=0, padx=14, pady=8, cursor="hand2"
        ).pack(side="left", padx=(10, 0))

        tk.Label(self, text="ผลลัพธ์ (Output)", bg=BG_MAIN, fg=SUCCESS,
                 font=(FONT_TH, 11, "bold"), anchor="w").pack(fill="x", padx=16)

        self.output_box = tk.Text(
            self, height=8, bg=BG_OUTPUT, fg=SUCCESS, insertbackground=SUCCESS,
            font=(FONT_CODE, 11), bd=0, highlightthickness=1,
            highlightbackground="#264a33", padx=12, pady=10, wrap="word"
        )
        self.output_box.pack(fill="both", expand=True, padx=16, pady=(4, 16))
        self.output_box.config(state="disabled")

    def _run_code(self):
        import io
        import contextlib

        code = self.code_input.get("1.0", "end")
        buffer = io.StringIO()
        try:
            with contextlib.redirect_stdout(buffer):
                exec(code, {"__builtins__": __builtins__}, {})
            result = buffer.getvalue()
            if not result.strip():
                result = "(โค้ดรันสำเร็จ แต่ไม่มีข้อความจาก print())"
        except Exception as e:
            result = f"เกิดข้อผิดพลาด (Error):\n{type(e).__name__}: {e}"

        self.output_box.config(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", result)
        self.output_box.config(state="disabled")

    def _clear_output(self):
        self.output_box.config(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.config(state="disabled")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("สื่อการเรียนรู้ Python: List และ String")
        self.geometry("980x680")
        self.minsize(860, 600)
        self.configure(bg=BG_MAIN)

        self._setup_style()
        self._build_header()
        self._build_tabs()

    def _setup_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background=BG_MAIN, borderwidth=0)
        style.configure(
            "TNotebook.Tab", background=BG_PANEL, foreground=TEXT_SUB,
            font=(FONT_TH, 12, "bold"), padding=(20, 10), borderwidth=0
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", BG_MAIN)],
            foreground=[("selected", ACCENT)],
        )
        style.configure("Panel.TFrame", background=BG_MAIN)

    def _build_header(self):
        header = tk.Frame(self, bg="#151622", height=70)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header, text="🐍  สื่อการเรียนรู้และทดลอง Python: List  &  String",
            bg="#151622", fg="#ffffff", font=(FONT_TH, 18, "bold")
        ).pack(side="left", padx=20, pady=10)

        tk.Label(
            header, text="แต่ละหัวข้อมี 5 ตัวอย่าง — เลือกจากรายการซ้ายแล้วกด \"รัน\"",
            bg="#151622", fg=TEXT_SUB, font=(FONT_TH, 10)
        ).pack(side="left", padx=(0, 20))

    def _build_tabs(self):
        container = tk.Frame(self, bg=BG_MAIN)
        container.pack(fill="both", expand=True, padx=16, pady=16)

        notebook = ttk.Notebook(container)
        notebook.pack(fill="both", expand=True)

        list_tab = TopicTab(notebook, "List (ลิสต์)", LIST_EXAMPLES, ACCENT)
        string_tab = TopicTab(notebook, "String (ข้อความ)", STRING_EXAMPLES, ACCENT2)
        playground_tab = PlaygroundTab(notebook)

        notebook.add(list_tab, text="📋  List")
        notebook.add(string_tab, text="🔤  String")
        notebook.add(playground_tab, text="🧪  ทดลองอิสระ")


if __name__ == "__main__":
    app = App()
    app.mainloop()