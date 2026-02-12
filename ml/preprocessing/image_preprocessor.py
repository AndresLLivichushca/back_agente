import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np

class ImagePreprocessor:

    def __init__(self, img_size=(224, 224)):
        self.img_size = img_size

    def preprocess_from_path(self, img_path: str):
        img = image.load_img(img_path, target_size=self.img_size)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        return img_array
