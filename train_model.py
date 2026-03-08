from tensorflow.keras.applications import Xception
from tensorflow.keras.layers import Dense,GlobalAveragePooling2D
from tensorflow.keras.models import Model

base_model = Xception(
weights="imagenet",
include_top=False,
input_shape=(224,224,3)
)

x = base_model.output
x = GlobalAveragePooling2D()(x)

x = Dense(256,activation="relu")(x)

predictions = Dense(1,activation="sigmoid")(x)

model = Model(inputs=base_model.input,outputs=predictions)

model.compile(
optimizer="adam",
loss="binary_crossentropy",
metrics=["accuracy"]
)

model.save("model/xception_deepfake.h5")