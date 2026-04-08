import torch
from transformers import ViTForImageClassification, ViTImageProcessor
import cv2
import numpy as np
from tkinter import messagebox
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ============================================================================
# PART 1: MODEL SETUP 
# ============================================================================

MODEL_NAME = 'google/vit-base-patch16-224'
NUM_CLASSES = 31 
MODEL_FILE_NAME = 'Bayan_Project_Final_Model.pth'
MODEL_SAVE_PATH = resource_path(MODEL_FILE_NAME) 

device = torch.device("cpu") 

try:
    model = ViTForImageClassification.from_pretrained(
        MODEL_NAME,
        num_labels=NUM_CLASSES,
        ignore_mismatched_sizes=True
    )
    model.load_state_dict(torch.load(MODEL_SAVE_PATH, map_location=device))
    model.to(device)
    model.eval() 
    
    processor = ViTImageProcessor.from_pretrained(MODEL_NAME)
    IMAGE_SIZE = processor.size['height']
    
    # Definition of prediction classes
    CLASSES = ['ع', 'ال', 'أ', 'ي', 'ض', 'د', 'ب', 'غ', 'ح', 'ه', 'ج', 'ك', 'خ', 'لا', 'ل', 'م', 'ن', 'ق', 'ر', 'ص', 'س', 'ش', 'ط', 'ت', 'ة', 'ذ', 'ث', 'و', 'ف', 'ظ', 'ز'] 

    print(" The Model was successfully uploaded.")

except FileNotFoundError:
    messagebox.showerror("Error", f"No weights file found: {MODEL_FILE_NAME}")
    exit()
except Exception as e:
    messagebox.showerror("Error", f"Model loading failed: {e}")
    exit()

# ============================================================================
# PART 2: INFERENCE FUNCTION 
# ============================================================================

def process_frame(image_frame, model, classes, device, image_size):
    
    if image_frame is None:
        return "No frame", 0.0, None
        
    height, width, _ = image_frame.shape
    crop_size = int(min(width, height) * 0.45) 
    center_x = width // 2
    center_y = height // 2
    
    x_min = center_x - crop_size // 2
    x_max = center_x + crop_size // 2
    y_min = center_y - crop_size // 2
    y_max = center_y + crop_size // 2

    cropped_hand_bgr = image_frame[y_min:y_max, x_min:x_max]
    
    if cropped_hand_bgr.size == 0:
        cv2.rectangle(image_frame, (x_min, y_min), (x_max, y_max), (0, 0, 255), 5)
        return "Failure of retribution", 0.0, image_frame
        
    cropped_hand_rgb = cv2.cvtColor(cropped_hand_bgr, cv2.COLOR_BGR2RGB) 
    input_image_resized = cv2.resize(cropped_hand_rgb, (image_size, image_size))

    input_tensor = torch.tensor(input_image_resized, dtype=torch.float32)
    input_tensor = input_tensor.permute(2, 0, 1) 
    input_tensor = input_tensor / 255.0  
    
    mean = torch.tensor([0.5, 0.5, 0.5]).view(-1, 1, 1)
    std = torch.tensor([0.5, 0.5, 0.5]).view(-1, 1, 1)
    input_tensor = (input_tensor - mean) / std
    input_tensor = input_tensor.unsqueeze(0).to(device) 

    # Make a prediction
    with torch.no_grad():
        outputs = model(input_tensor)
        logits = outputs.logits
        predicted_class_idx = torch.argmax(logits, dim=1).item()
        
        probabilities = torch.nn.functional.softmax(logits, dim=-1)
        confidence = probabilities[0, predicted_class_idx].item()
        predicted_char = classes[predicted_class_idx]

    cv2.rectangle(image_frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 5)
    
    return predicted_char, confidence, image_frame

# ============================================================================
# PART 3: Exposing Core Components for GUI
# ============================================================================

CORE_COMPONENTS = {
    'model': model,
    'classes': CLASSES,
    'device': device,
    'image_size': IMAGE_SIZE,
    'process_frame': process_frame
}