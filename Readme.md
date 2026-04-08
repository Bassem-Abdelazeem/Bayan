# Bayan – Arabic Sign Language Recognition

**Name:** Bassem Abdelazeem Salama  
**Project Type:** Desktop Application | Deep Learning | Computer Vision | GUI  
**Status:** Completed

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Problem Definition](#problem-definition)
3. [Features](#features)
4. [Dataset](#dataset)
5. [Model Architecture](#model-architecture)
6. [Installation](#installation)
7. [Usage](#usage)
8. [Challenges and Solutions](#challenges-and-solutions)
9. [Performance](#performance)
10. [Future Recommendations](#future-recommendations)
11. [License](#license)

---

## Project Overview

**Bayan** is a real-time Arabic Sign Language Recognition system designed to bridge the communication gap between hearing-impaired individuals and non-sign-language speakers.  
It leverages deep learning and computer vision techniques to translate hand gestures into Arabic letters, providing instant textual feedback through a modern GUI.

The system consists of two main components:

1. **Deep Learning Model (ViT-based)**:

   - Vision Transformer (ViT) for hand gesture classification.
   - Trained on 31 classes representing Arabic letters and common letter combinations.
   - Processes and normalizes input images before classification.

2. **Graphical User Interface (GUI)**:
   - Built using CustomTkinter (CTk) for a sleek, interactive experience.
   - Supports live camera input and image uploads.
   - Displays predicted letters and highlights the detected hand region.

---

## Problem Definition

Instant communication is challenging for individuals with hearing impairments. Most people do not understand sign language, creating social and educational barriers.

**Solution:** Bayan translates Arabic sign language gestures into written Arabic letters in real-time, enabling effective communication and social inclusion.

---

## Features

- **Real-time camera input:** Detects and predicts hand gestures live.
- **Image upload:** Supports prediction on static images.
- **Annotated hand region:** Highlights the detected hand for better user understanding.
- **Reset and exit controls:** Easy-to-use GUI controls.
- **Standalone application:** Packaged via PyInstaller for cross-platform deployment.

---

## Dataset

- **Source:** Collected dataset containing 8,128 images of Arabic hand signs.
- **Classes:** 31 letters (including common combinations such as "ال" and "لا").
- **Splitting:** 80% training, 10% validation, 10% test sets.
- **Preprocessing:** Images resized to 224×224, normalized, and converted to tensors.
- **Augmentation:** Random rotation, color jitter, affine transforms, horizontal flipping to improve generalization.

---

## Model Architecture

- **Base Model:** Vision Transformer (ViT) - `google/vit-base-patch16-224`
- **Training Strategy:**
  - Fine-tuning last layers initially, then full fine-tuning.
  - Dropout (30%) before classifier to reduce overfitting.
  - Optimizer: AdamW with ReduceLROnPlateau scheduler.
- **Loss Function:** Cross-entropy.
- **Batch Size:** 64
- **Performance:** Achieved **96.18% accuracy** on the test set.

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Bassem-Abdelazeem/Bayan.git
   cd Bayan
   ```
