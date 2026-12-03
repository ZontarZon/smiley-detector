import os
import keras
import tensorflow as tf

# Test prediction.
# Note that the Vercel frontend api does not use the .keras file, but rather,
# the .onnx file. You'll need to run convert_model.py to create a .onnx file
# for the model. This allows you to predict without having to include
# tensorflow in your pip requirements (it's way too chunky).
if __name__ == '__main__':
    imgPath = input()
    model = keras.models.load_model('./models/model_2.keras')
    # Read in target file (an image)
    img = tf.io.read_file(imgPath)

    # Decode the read file into a tensor & ensure 3 colour channels 
    img = tf.image.decode_image(img, channels=3)
    img = tf.expand_dims(img, axis=0) # add an extra dimension at axis 0
    pred = model.predict(img)
    print(pred)
