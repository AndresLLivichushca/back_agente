import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam

from .config import (
    IMG_SIZE,
    LEARNING_RATE,
)


class Trainer:

    def build_model(self, num_classes: int):
        base_model = MobileNetV2(
            weights="imagenet",
            include_top=False,
            input_shape=(*IMG_SIZE, 3)
        )

        base_model.trainable = False

        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        outputs = Dense(num_classes, activation="softmax")(x)

        model = Model(inputs=base_model.input, outputs=outputs)

        model.compile(
            optimizer=Adam(learning_rate=LEARNING_RATE),
            loss="categorical_crossentropy",
            metrics=["accuracy"]
        )

        return model
