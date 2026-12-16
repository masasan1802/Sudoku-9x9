import random
import tkinter as tk
from tkinter import messagebox

def make_board(empty_cell=40):
    num=list(range(1,10))
    random.shuffle(num)

    board=[]
    for i in range(9):
        row=[]
        for j in range(9):
            position=(i*3+i//3 +j)%9
            row.append(num[position])
        board.append(row)

    new_board=[]
    group_row1,group_row2,group_row3=[0,1,2],[3,4,5],[6,7,8]
    random.shuffle(group_row1)
    random.shuffle(group_row2)
    random.shuffle(group_row3)
    group_row=group_row1+group_row2+group_row3
    for k in group_row:
        new_board.append(board[k])

    board_col=[list(col) for col in zip(*new_board)]
    gr_col1,gr_col2,gr_col3=[0,1,2],[3,4,5],[6,7,8]
    random.shuffle(gr_col1)
    random.shuffle(gr_col2)
    random.shuffle(gr_col3)
    gr_col= gr_col1+gr_col2+gr_col3
    new_board_col=[]
    for m in gr_col:
        new_board_col.append(board_col[m])

    new_board_row=[list(r) for r in zip(*new_board_col)]

    full_cell=[]
    for x in range(9):
        for y in range(9):
            full_cell.append((x,y))
    random.shuffle(full_cell)

    for i in range(empty_cell):
        x,y=full_cell[i]
        new_board_row[x][y]=0

    return new_board_row

def valid_value(board,x,y,val):
    for i in range(9):
        if i != y and board[x][i] == val:
            return False
        if i != x and board[i][y] == val:
            return False
        
    x0 = (x // 3) * 3
    y0 = (y // 3) * 3
    for i in range(x0, x0 + 3):
        for j in range(y0, y0 + 3):
            if (i, j) != (x, y) and board[i][j] == val:
                return False
    return True

def solve(board):
    for x in range(9):
        for y in range(9):
            if board[x][y] == 0:
                for val in range(1, 10):
                    if valid_value(board, x, y, val):
                        board[x][y] = val
                        if solve(board):
                            return True
                        board[x][y] = 0  # Quay lui nếu đi vào ngõ cụt
                return False
    return True

def you_win(board):
    for x in range(9):
        for y in range(9):
            val=board[x][y]
            if val==0 or not valid_value(board ,x,y,val):
                return False
    return True

COLORS = {
    "bg_main": "#0f172a",       # Nền cửa sổ chính (xanh đen sâu)
    "bg_card": "#1e293b",       # Nền thẻ / nút phụ
    "bg_cell": "#1e293b",       # Nền ô trống thường
    "bg_origin": "#172033",     # Nền ô đề bài gốc
    "bg_peer": "#273549",       # Nền ô cùng hàng / cột / khối 3x3
    "bg_same": "#1e3a5f",       # Nền ô có cùng chữ số với ô đang chọn
    "bg_selected": "#312e81",   # Nền ô đang được chọn
    "bg_error": "#4c1d24",      # Nền ô vi phạm luật Sudoku
    "border_outer": "#475569",  # Đường kẻ phân cách các khối 3x3
    "border_inner": "#0f172a",  # Đường kẻ mảnh giữa các ô trong khối
    "fg_title": "#f8fafc",      # Chữ tiêu đề chính
    "fg_muted": "#94a3b8",      # Chữ phụ / chú thích
    "fg_origin": "#f1f5f9",     # Số đề bài gốc (trắng sáng)
    "fg_user": "#38bdf8",       # Số người chơi điền (xanh cyan)
    "fg_error": "#fb7185",      # Số điền sai luật (đỏ hồng)
    "accent": "#6366f1",        # Màu nhấn nút chính
    "accent_hover": "#4f46e5",
}

FONT_FAMILY = "DejaVu Sans"

ori_board, play_board, select_cell, buttons = [], [], None, []
current_empty = 40
elapsed_seconds = 0
timer_running = False
level_buttons = {}

def copy_board(board):
    new_copy = []
    for row in board:
        new_copy.append(row[:])
    return new_copy

def is_peer_cell(x1, y1, x2, y2):
    return (
        x1 == x2
        or y1 == y2
        or ((x1 // 3) == (x2 // 3) and (y1 // 3) == (y2 // 3))
    )

def update_timer():
    global elapsed_seconds
    if timer_running:
        elapsed_seconds += 1
        mins = elapsed_seconds // 60
        secs = elapsed_seconds % 60
        lbl_timer.config(text=f"Thời gian  {mins:02d}:{secs:02d}")
        root.after(1000, update_timer)

def update_ui():
    selected_val = 0
    if select_cell is not None:
        sx, sy = select_cell
        selected_val = play_board[sx][sy]

    for x in range(9):
        for y in range(9):
            val = play_board[x][y]
            is_origin = (ori_board[x][y] != 0)
            is_selected = (select_cell == (x, y))
            is_invalid = (val != 0 and not valid_value(play_board, x, y, val))

            # 1. Xác định màu nền theo thứ tự ưu tiên trực quan
            if is_selected:
                bg_color = COLORS["bg_selected"]
            elif is_invalid:
                bg_color = COLORS["bg_error"]
            elif selected_val != 0 and val == selected_val:
                bg_color = COLORS["bg_same"]
            elif select_cell is not None and is_peer_cell(x, y, select_cell[0], select_cell[1]):
                bg_color = COLORS["bg_peer"]
            elif is_origin:
                bg_color = COLORS["bg_origin"]
            else:
                bg_color = COLORS["bg_cell"]

            # 2. Xác định màu chữ
            if is_origin:
                fg_color = COLORS["fg_origin"]
            elif is_invalid:
                fg_color = COLORS["fg_error"]
            else:
                fg_color = COLORS["fg_user"]

            text_val = "" if val == 0 else str(val)
            buttons[x][y].config(text=text_val, bg=bg_color, fg=fg_color)

def on_select_cell(x, y):
    global select_cell
    select_cell = (x, y)
    update_ui()

def apply_number(val):
    global timer_running
    if select_cell is None:
        lbl_status.config(text="Hãy bấm chọn một ô trống trên bàn cờ trước.", fg=COLORS["fg_muted"])
        return

    x, y = select_cell
    if ori_board[x][y] != 0:
        lbl_status.config(text="Ô này thuộc đề bài gốc nên không thể sửa.", fg=COLORS["fg_error"])
        return

    play_board[x][y] = val
    update_ui()

    if val == 0:
        lbl_status.config(text=f"Đã xóa giá trị tại ô ({x + 1}, {y + 1}).", fg=COLORS["fg_muted"])
        return

    if not valid_value(play_board, x, y, val):
        lbl_status.config(
            text=f"Ô ({x + 1}, {y + 1}) = {val} bị trùng hàng, cột hoặc khối 3x3!",
            fg=COLORS["fg_error"],
        )
    else:
        lbl_status.config(
            text=f"Đã điền {val} vào ô ({x + 1}, {y + 1}).",
            fg=COLORS["fg_user"],
        )

    if you_win(play_board):
        timer_running = False
        mins = elapsed_seconds // 60
        secs = elapsed_seconds % 60
        lbl_status.config(text="Hoàn thành xuất sắc bàn Sudoku!", fg="#34d399")
        messagebox.showinfo(
            "Chúc mừng",
            f"Bạn đã giải xong bàn Sudoku trong {mins:02d}:{secs:02d}!",
        )

def set_difficulty(empty_cnt):
    global current_empty
    current_empty = empty_cnt
    for cnt, btn in level_buttons.items():
        if cnt == empty_cnt:
            btn.config(bg=COLORS["accent"], fg="#ffffff")
        else:
            btn.config(bg=COLORS["bg_card"], fg=COLORS["fg_muted"])
    new_game(ask=False)

def new_game(ask=True):
    global ori_board, play_board, select_cell, elapsed_seconds, timer_running
    if ask:
        if not messagebox.askyesno("Ván mới", "Tạo ván Sudoku mới?"):
            return

    ori_board = make_board(current_empty)
    play_board = copy_board(ori_board)
    select_cell = None
    elapsed_seconds = 0
    lbl_timer.config(text="Thời gian  00:00")

    was_stopped = not timer_running
    timer_running = True
    if was_stopped:
        root.after(1000, update_timer)

    update_ui()
    clues = 81 - current_empty
    lbl_status.config(text=f"Ván mới ({clues} ô gợi ý). Chọn ô trống để bắt đầu.", fg=COLORS["fg_muted"])

def reset_game():
    global play_board
    play_board = copy_board(ori_board)
    update_ui()
    lbl_status.config(text="Đã đưa bàn cờ về trạng thái ban đầu.", fg=COLORS["fg_muted"])

def auto_solve():
    global play_board, timer_running
    if not messagebox.askyesno("Tự giải", "Tự động điền lời giải cho đề này?"):
        return

    play_board = copy_board(ori_board)
    solve(play_board)
    timer_running = False
    update_ui()
    lbl_status.config(text="Đã hiển thị lời giải bằng thuật toán quay lui.", fg="#34d399")

def on_key_press(event):
    global select_cell
    if select_cell is None:
        return
    x, y = select_cell

    # Hỗ trợ di chuyển ô bằng 4 phím mũi tên
    arrows = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
    if event.keysym in arrows:
        dx, dy = arrows[event.keysym]
        select_cell = ((x + dx) % 9, (y + dy) % 9)
        update_ui()
        return

    if event.keysym in ("BackSpace", "Delete") or event.char == "0":
        apply_number(0)
    elif event.char in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
        apply_number(int(event.char))

def make_flat_button(parent, text, command, bg, fg, active_bg, width=9, pady=6):
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=fg,
        activebackground=active_bg,
        activeforeground="#ffffff",
        font=(FONT_FAMILY, 10, "bold"),
        bd=0,
        highlightthickness=0,
        relief=tk.FLAT,
        cursor="hand2",
        width=width,
        pady=pady,
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=active_bg))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn

root = tk.Tk()
root.title("Sudoku 9x9")
root.configure(bg=COLORS["bg_main"])
root.resizable(False, False)

container = tk.Frame(root, bg=COLORS["bg_main"], padx=22, pady=18)
container.pack()

# 2. Phần đầu: Tiêu đề + Đồng hồ
header = tk.Frame(container, bg=COLORS["bg_main"])
header.pack(fill=tk.X, pady=(0, 12))

tk.Label(
    header,
    text="SUDOKU",
    font=(FONT_FAMILY, 20, "bold"),
    bg=COLORS["bg_main"],
    fg=COLORS["fg_title"],
).pack(side=tk.LEFT)

lbl_timer = tk.Label(
    header,
    text="Thời gian  00:00",
    font=(FONT_FAMILY, 11, "bold"),
    bg=COLORS["bg_card"],
    fg=COLORS["fg_user"],
    padx=12,
    pady=6,
)
lbl_timer.pack(side=tk.RIGHT)

level_bar = tk.Frame(container, bg=COLORS["bg_main"])
level_bar.pack(fill=tk.X, pady=(0, 12))

tk.Label(
    level_bar,
    text="Mức độ:",
    font=(FONT_FAMILY, 10),
    bg=COLORS["bg_main"],
    fg=COLORS["fg_muted"],
).pack(side=tk.LEFT, padx=(0, 8))

for label_text, empty_val in [("Dễ", 30), ("Vừa", 40), ("Khó", 50)]:
    btn_lvl = tk.Button(
        level_bar,
        text=label_text,
        command=lambda v=empty_val: set_difficulty(v),
        bg=COLORS["accent"] if empty_val == current_empty else COLORS["bg_card"],
        fg="#ffffff" if empty_val == current_empty else COLORS["fg_muted"],
        activebackground=COLORS["accent_hover"],
        activeforeground="#ffffff",
        font=(FONT_FAMILY, 9, "bold"),
        bd=0,
        highlightthickness=0,
        relief=tk.FLAT,
        cursor="hand2",
        width=6,
        pady=4,
    )
    btn_lvl.pack(side=tk.LEFT, padx=3)
    level_buttons[empty_val] = btn_lvl

outer_frame = tk.Frame(container, bg=COLORS["border_outer"], padx=2, pady=2)
outer_frame.pack()

box_frames = []
for bx in range(3):
    row_frames = []
    for by in range(3):
        box = tk.Frame(outer_frame, bg=COLORS["border_inner"], padx=1, pady=1)
        box.grid(row=bx, column=by, padx=1, pady=1)
        row_frames.append(box)
    box_frames.append(row_frames)

for x in range(9):
    row_cells = []
    for y in range(9):
        cell = tk.Label(
            box_frames[x // 3][y // 3],
            text="",
            width=3,
            height=1,
            font=(FONT_FAMILY, 15, "bold"),
            bg=COLORS["bg_cell"],
            fg=COLORS["fg_origin"],
            cursor="hand2",
            pady=6,
        )
        cell.grid(row=x % 3, column=y % 3, padx=1, pady=1)
        cell.bind("<Button-1>", lambda e, rx=x, ry=y: on_select_cell(rx, ry))
        row_cells.append(cell)
    buttons.append(row_cells)

lbl_status = tk.Label(
    container,
    text="Chọn ô trống rồi bấm số hoặc gõ phím 1-9.",
    font=(FONT_FAMILY, 10),
    bg=COLORS["bg_main"],
    fg=COLORS["fg_muted"],
    pady=10,
)
lbl_status.pack()

numpad = tk.Frame(container, bg=COLORS["bg_main"])
numpad.pack(pady=(0, 12))

for digit in range(1, 10):
    make_flat_button(
        numpad,
        text=str(digit),
        command=lambda d=digit: apply_number(d),
        bg=COLORS["bg_card"],
        fg=COLORS["fg_title"],
        active_bg=COLORS["accent"],
        width=3,
        pady=6,
    ).pack(side=tk.LEFT, padx=2)

make_flat_button(
    numpad,
    text="Xóa",
    command=lambda: apply_number(0),
    bg="#334155",
    fg=COLORS["fg_error"],
    active_bg="#475569",
    width=4,
    pady=6,
).pack(side=tk.LEFT, padx=(6, 0))

toolbar = tk.Frame(container, bg=COLORS["bg_main"])
toolbar.pack()

make_flat_button(
    toolbar,
    text="Ván mới",
    command=lambda: new_game(True),
    bg=COLORS["accent"],
    fg="#ffffff",
    active_bg=COLORS["accent_hover"],
    width=11,
    pady=7,
).pack(side=tk.LEFT, padx=5)

make_flat_button(
    toolbar,
    text="Làm lại",
    command=reset_game,
    bg=COLORS["bg_card"],
    fg=COLORS["fg_title"],
    active_bg="#334155",
    width=11,
    pady=7,
).pack(side=tk.LEFT, padx=5)

make_flat_button(
    toolbar,
    text="Tự giải",
    command=auto_solve,
    bg=COLORS["bg_card"],
    fg="#34d399",
    active_bg="#334155",
    width=11,
    pady=7,
).pack(side=tk.LEFT, padx=5)

root.bind("<Key>", on_key_press)
new_game(ask=False)
root.mainloop()