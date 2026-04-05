# super_resolution.py

import torch
import torch.nn as nn
import cv2
import numpy as np
from PIL import Image
import os
from sr_model.vdsr_model import VDSR  # Correct import


class SuperResolutionModel:
    def __init__(self, model_path):
        self.model = VDSR()
        self.model.load_state_dict(torch.load(model_path))   # Load the pre-trained model

    def enhance_image(self, image_path):
        image = cv2.imread(image_path)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)  # Convert to RGB
        image = self.prepare_image(image)
        with torch.no_grad():
            enhanced_image = self.model(image)
        return enhanced_image

    def prepare_image(self, image):
        # Normalize and prepare image for model
        image = cv2.resize(image, (64, 64))  # Resize image to the expected input size
        image = np.transpose(image, (2, 0, 1))  # Convert HWC to CHW
        image = torch.FloatTensor(image) / 255.0  # Normalize to [0, 1]
        image = image.unsqueeze(0)  # Add batch dimension
        return image

    def save_image(self, image_tensor, save_path):
        image = image_tensor.squeeze(0).cpu().numpy()  # Remove batch dimension
        image = np.transpose(image, (1, 2, 0))  # Convert back to HWC
        image = (image * 255).astype(np.uint8)  # Rescale to [0, 255]
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  # Convert to BGR for saving
        cv2.imwrite(save_path, image)
