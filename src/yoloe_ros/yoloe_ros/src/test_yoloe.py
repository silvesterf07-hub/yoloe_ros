from ultralytics import YOLOE

# Initialize a YOLOE model
model = YOLOE("/home/qiy/py/yoloE/yoloe-v8s-seg.pt")  # or yoloe-26s/m-seg.pt for different sizes

# Set text prompt to detect person and bus. You only need to do this once after you load the model.
# model.set_classes(["person", "bus"])
model.set_classes(["Black clothe jeans person"])

# Run detection on the given image
results = model.predict("bus.png")

# Show results
results[0].show()