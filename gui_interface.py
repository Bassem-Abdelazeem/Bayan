from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
import customtkinter as ctk
import os

try:
    from app_logic import CORE_COMPONENTS, process_frame
    model = CORE_COMPONENTS['model']
    CLASSES = CORE_COMPONENTS['classes']
    device = CORE_COMPONENTS['device']
    IMAGE_SIZE = CORE_COMPONENTS['image_size']
except ImportError:
    messagebox.showerror("Error", "Make sure the file 'app_logic.py' is present and the mediapipe library is installed.")
    exit()

cap = None
is_running = False

# ---------------- THEME & COLORS ----------------
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

BG_COLOR = "#0B0F23"
FRAME_COLOR = "#161F36"
DISPLAY_COLOR = "#1F2B47"
ACCENT_COLOR = "#1E90FF"
HOVER_COLOR = "#3CAFFF"
CORNER_RADIUS = 15

# ---------------- HELPER FUNCTIONS ----------------
def get_camera_index():
    for i in range(5):
        cap_test = cv2.VideoCapture(i)
        if cap_test.isOpened():
            cap_test.release()
            return i
    return -1

def update_display(char, conf, img_frame):
    display_label.pack_forget()
    camera_label.pack(fill='both', expand=True)

    color = ACCENT_COLOR if not char.startswith("Error") else "#FF6347"
    result_label.configure(text=char, text_color=color)
    result_frame.configure(border_color=color)

    if img_frame is not None:
        img_rgb = cv2.cvtColor(img_frame, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)
        
        w, h = display_frame_area.winfo_width(), display_frame_area.winfo_height()
        img_pil.thumbnail((w, h))
        
        img_tk = ImageTk.PhotoImage(img_pil)
        camera_label.configure(image=img_tk)
        camera_label.image = img_tk

# ---------------- VIDEO STREAM ----------------
def start_camera():
    global cap, is_running
    if is_running: stop_camera()

    index = get_camera_index()
    if index == -1:
        messagebox.showerror("Error," "Camera not available.")
        return

    cap = cv2.VideoCapture(index)
    is_running = True
    open_button.configure(state='disabled')
    add_photo_button.configure(state='disabled')
    reset_btn.configure(state='normal')
    display_label.pack_forget()
    update_frame()

def stop_camera():
    global cap, is_running
    if cap: cap.release()
    is_running = False
    if hasattr(root, "after_id") and root.after_id: root.after_cancel(root.after_id)

def update_frame():
    global cap, is_running
    if not is_running or cap is None: return
    ret, frame = cap.read()
    if ret:
        frame = cv2.flip(frame, 1)
        char, conf, annotated = process_frame(frame, model, CLASSES, device, IMAGE_SIZE)
        update_display(char, conf, annotated)
    root.after_id = root.after(10, update_frame)

# ---------------- IMAGE UPLOAD ----------------
def select_image():
    stop_camera()
    path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.jpeg *.png")])
    if not path: return

    if not os.path.exists(path):
        messagebox.showerror("Error," "The specified file does not exist.")
        return

    try:
        img_pil = Image.open(path).convert("RGB")
        img_np = np.array(img_pil, dtype=np.uint8)[:, :, ::-1]  # RGB -> BGR
        img_np_copy = img_np.copy()
        
        char, conf, annotated_np = process_frame(img_np_copy, model, CLASSES, device, IMAGE_SIZE)

        img_rgb = cv2.cvtColor(annotated_np, cv2.COLOR_BGR2RGB)
        img_pil_annotated = Image.fromarray(img_rgb)

        w, h = display_frame_area.winfo_width(), display_frame_area.winfo_height()
        img_pil_annotated.thumbnail((w, h))
        img_tk = ImageTk.PhotoImage(img_pil_annotated)
        
        camera_label.configure(image=img_tk)
        camera_label.image = img_tk
        camera_label.pack(fill='both', expand=True)
        display_label.pack_forget()

        color = ACCENT_COLOR if not char.startswith("Error") else "#FF6347"
        result_label.configure(text=char, text_color=color)
        result_frame.configure(border_color=color)

        open_button.configure(state='disabled')
        add_photo_button.configure(state='disabled')
        reset_btn.configure(state='normal')

    except Exception as e:
        messagebox.showerror("Error", f"Image loading failed: {e}")

# ---------------- RESET FUNCTION ----------------
def reset_app():
    stop_camera()
    
    open_button.configure(state='normal')
    add_photo_button.configure(state='normal')
    reset_btn.configure(state='disabled')
    
    result_label.configure(text="Letter", text_color="white")
    result_frame.configure(border_color=ACCENT_COLOR)
    
    camera_label.pack_forget()
    camera_label.image = None
    display_label.pack(expand=True)
    if hasattr(camera_label, 'image_ref'):
        delattr(camera_label, 'image_ref')


# ---------------- GUI ----------------
root = ctk.CTk()
root.title("Hand Sign Recognizer Pro")
root.geometry("950x650")
root.configure(fg_color=BG_COLOR)

def on_close():
    stop_camera()
    root.destroy()
root.protocol("WM_DELETE_WINDOW", on_close)

# --- MAIN FRAME ---
main_frame = ctk.CTkFrame(root, fg_color=FRAME_COLOR, corner_radius=CORNER_RADIUS)
main_frame.pack(fill='both', expand=True, padx=20, pady=20)
main_frame.grid_columnconfigure(1, weight=1)
main_frame.grid_rowconfigure(0, weight=1)

# --- BUTTON PANEL ---
button_panel = ctk.CTkFrame(main_frame, fg_color=FRAME_COLOR)
button_panel.grid(row=0, column=0, sticky='n', padx=10, pady=10)

add_photo_button = ctk.CTkButton(button_panel, text="📂 Add Photo", command=select_image,
                                 fg_color=ACCENT_COLOR, hover_color=HOVER_COLOR,
                                 text_color="white", width=180, height=50,
                                 font=ctk.CTkFont(size=16, weight="bold"))
add_photo_button.pack(pady=10)

open_button = ctk.CTkButton(button_panel, text="📷 Open Camera", command=start_camera,
                            fg_color=ACCENT_COLOR, hover_color=HOVER_COLOR,
                            text_color="white", width=180, height=50,
                            font=ctk.CTkFont(size=16, weight="bold"))
open_button.pack(pady=10)

icon_frame = ctk.CTkFrame(button_panel, fg_color=FRAME_COLOR)
icon_frame.pack(pady=20)

reset_btn = ctk.CTkButton(icon_frame, text="↺", command=reset_app,
                          fg_color="#FFC107", hover_color="#FFA500",
                          text_color="black", width=60, height=45, corner_radius=CORNER_RADIUS,
                          state='disabled')
reset_btn.pack(side='left', padx=5)

exit_btn = ctk.CTkButton(icon_frame, text="EXIT", command=on_close,
                         fg_color="#DC3545", hover_color="#B02A37",
                         text_color="white", width=60, height=45, corner_radius=CORNER_RADIUS)
exit_btn.pack(side='left', padx=5)

# --- DISPLAY PANEL ---
display_panel = ctk.CTkFrame(main_frame, fg_color=FRAME_COLOR)
display_panel.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)
display_panel.grid_rowconfigure(0, weight=1)
display_panel.grid_columnconfigure(0, weight=1)

display_frame_area = ctk.CTkFrame(display_panel, fg_color=DISPLAY_COLOR,
                                  corner_radius=CORNER_RADIUS,
                                  border_width=3, border_color=ACCENT_COLOR)
display_frame_area.pack(fill='both', expand=True, padx=10, pady=10)

display_label = ctk.CTkLabel(display_frame_area, text="BAYAN",
                             text_color=ACCENT_COLOR,
                             font=ctk.CTkFont(family="Courier", size=55, weight="bold"))
display_label.pack(expand=True)

camera_label = ctk.CTkLabel(display_frame_area, text="", fg_color=DISPLAY_COLOR)

result_frame = ctk.CTkFrame(display_panel, fg_color=BG_COLOR, corner_radius=CORNER_RADIUS,
                            border_width=3, border_color=ACCENT_COLOR)
result_frame.pack(pady=10)
result_label = ctk.CTkLabel(result_frame, text="Letter", text_color="white",
                            font=ctk.CTkFont(size=40, weight="bold"), width=220, height=60)
result_label.pack(padx=10, pady=10)

root.after_id = None
root.mainloop()