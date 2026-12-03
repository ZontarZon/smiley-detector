# @source https://www.kaggle.com/code/mostafizur1997/binary-image-classification-using-cnn
import os
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets
from torchvision.transforms import v2
from torchvision.io import decode_image
from PIL import Image as PImage
from tensorflow.keras.layers import Conv2D, MaxPool2D, Flatten, Dense
from tensorflow.keras.callbacks import LearningRateScheduler
from tensorflow.keras import ops

import pandas as pd
import random  # Add this line to import the 'random' module
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator

datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    rotation_range=60,
    horizontal_flip=True,
    vertical_flip=True,
)

# Directories
train_dir = "./Train_Test_Folder/train/"
test_dir = "./Train_Test_Folder/test/"

# Data generators
batch_size = 32
image_size = (300, 300)
class_mode = "binary"
train_data = datagen.flow_from_directory(
    train_dir, batch_size=batch_size, target_size=image_size, class_mode=class_mode
)
valid_data = datagen.flow_from_directory(
    test_dir, batch_size=batch_size, target_size=image_size, class_mode=class_mode
)
lr = 0.05


def train_model():
    # The CNN model
    model_2 = tf.keras.Sequential(
        [
            Conv2D(10, 3, activation="relu", input_shape=(300, 300, 3)),
            MaxPool2D(3),
            MaxPool2D(3),
            Conv2D(10, 3, activation="relu"),
            MaxPool2D(3),
            MaxPool2D(3),
            Flatten(),
            Dense(1, activation="sigmoid"),
        ]
    )
    epochs = 30

    # Model 2
    model_2.compile(
        loss="binary_crossentropy",
        optimizer=tf.keras.optimizers.Nadam(weight_decay=0.01),
        metrics=["precision"],
    )
    history_2 = model_2.fit(
        train_data,
        epochs=epochs,
        validation_data=valid_data,
        validation_steps=len(valid_data),
    )
    model_2.summary()
    plot = pd.DataFrame(history_2.history).plot(figsize=(10, 7))
    model_2.save(
        "./models/model_2.keras"
    )  # The file needs to end with the .keras extension

    plot.set_xlabel("Epochs")
    plt.show()


def view_random_image(target_dir, target_class):
    # Setup target directory (we'll view images from here)
    target_folder = os.path.join(target_dir, target_class)

    # Get a random image path
    random_image = random.choice(os.listdir(target_folder))

    # Read in the image and plot it using matplotlib
    imgPath = os.path.join(target_folder, random_image)
    img = PImage.open(imgPath)
    plt.imshow(img)
    plt.title(target_class)
    plt.axis("off")
    plt.show()
    return img


# Uncomment to view a sample image
# view_random_image("./Train_Test_Folder/train/", "no")
train_model()
