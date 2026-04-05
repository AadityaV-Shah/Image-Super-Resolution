import torch
import torch.nn as nn
import torch.optim as optim
import torchvision.transforms as transforms
from torch.utils.data import DataLoader, Dataset
from PIL import Image
import os


# Define the VDSR (Very Deep Super-Resolution) model architecture
class VDSR(nn.Module):
    def __init__(self):
        super(VDSR, self).__init__()
        
        # Define the layers of the VDSR model
        self.conv1 = nn.Conv2d(3, 64, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv3 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv4 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv5 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv6 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv7 = nn.Conv2d(64, 64, kernel_size=3, padding=1)
        self.conv8 = nn.Conv2d(64, 3, kernel_size=3, padding=1)

        # ReLU activation function
        self.relu = nn.ReLU()

    def forward(self, x):
        # Forward pass through the layers
        x1 = self.relu(self.conv1(x))
        x2 = self.relu(self.conv2(x1))
        x3 = self.relu(self.conv3(x2))
        x4 = self.relu(self.conv4(x3))
        x5 = self.relu(self.conv5(x4))
        x6 = self.relu(self.conv6(x5))
        x7 = self.relu(self.conv7(x6))
        output = self.conv8(x7)
        
        return output

# Function to load a pretrained model
def load_pretrained_model(model, model_path):
    if os.path.exists(model_path):
        model.load_state_dict(torch.load(model_path))
        
# Function to preprocess the image and convert it to a tensor
def preprocess_image(image_path):
    image = Image.open(image_path).convert('RGB')
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])
    image = transform(image)
    image = image.unsqueeze(0)  # Add batch dimension
    return image


# Function to post-process the image (convert tensor back to image)
def postprocess_image(tensor_image):
    transform = transforms.Compose([
        transforms.Normalize(mean=[0.0, 0.0, 0.0], std=[1.0, 1.0, 1.0]),  # Reverse the normalization
        transforms.ToPILImage()
    ])
    image = tensor_image.squeeze(0)  # Remove batch dimension
    image = transform(image)
    return image


# Example function to enhance an image using the VDSR model
def enhance_image(model, image_path):
    image = preprocess_image(image_path)
    with torch.no_grad():  # Disable gradient tracking
        output = model(image)
    output_image = postprocess_image(output)
    return output_image

