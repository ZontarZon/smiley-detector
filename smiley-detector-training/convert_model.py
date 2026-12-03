import tensorflow as tf
import tf2onnx
import onnx

# Converting the model's .keras file to .onnx will allow using the onnx
# python library in the api, which is much lighter than keras due to its
# independence from tensorflow. Vercel only allows up to 500mb bundles for
# free deployment, so having tensorflow/keras in the pip requirements is a
# no-go.
model = tf.keras.models.load_model("models/model_2.keras")

input_signature = [
    tf.TensorSpec(
        shape=model.inputs[0].shape, dtype=model.inputs[0].dtype, name="input"
    )
]


@tf.function(input_signature=input_signature)
def model_function(x):
    return model(x, training=False)


concrete_function = model_function.get_concrete_function()

onnx_model, _ = tf2onnx.convert.from_function(
    model_function, input_signature=input_signature, opset=17
)

onnx.save(onnx_model, "models/model_2.onnx")
