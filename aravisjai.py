
import gi, time, cv2
gi.require_version('Aravis', '0.6')
from gi.repository import Aravis
import numpy as np

cam = Aravis.Camera.new(None)
dev = cam.get_device()
print("=== Camera Info ===")
print("Vendor:   ", cam.get_vendor_name())
print("Model:    ", cam.get_model_name())
print("Sensor:   ", cam.get_sensor_size())
print("ID:       ", cam.get_device_id())
print("BINNING:  ", cam.get_binning())
print()

#cam.set_frame_rate(500)
cam.set_frame_rate(2000)
#cam.uv_set_bandwidth(3040)
cam.set_pixel_format(Aravis.PIXEL_FORMAT_MONO_8)
sensor_width, sensor_height = cam.get_sensor_size()
bin_x, bin_y = cam.get_binning()
max_width = sensor_width // bin_x
max_height = sensor_height // bin_y
cam.set_binning(2, 1) #not working with 2/2 for some reason
#cam.set_exposure_time(1700)
cam.set_exposure_time(100)
#cam.set_region(0, 0, 960, 360)
#cam.set_region(0, 0, 960, 160)
cam.set_region(0, 0, 960, 40)
# Step 4: Set full resolution for current binning
#cam.set_region(0, 0, 640, 200)
stream = cam.create_stream(None, None)
payload = cam.get_payload()
for i in range(30):
    stream.push_buffer(Aravis.Buffer.new_allocate(payload))

cam.start_acquisition()

print("Streaming... Press ESC to quit.")
frame_count = 0
fps_start = time.time()

while True:
    buffer = stream.pop_buffer()
    if buffer:
        data = buffer.get_data()
        width = buffer.get_image_width()
        height = buffer.get_image_height()
        image = np.frombuffer(data, dtype=np.uint8).reshape((height, width))
        frame_count += 1
        # Show FPS every second
        elapsed = time.time() - fps_start
        if elapsed >= 1.0:
            print(f"FPS: {frame_count / elapsed:.2f}", width,height)
            fps_start = time.time()
            frame_count = 0
            #cv2.imshow("Camera", image)
        stream.push_buffer(buffer)

    #key = cv2.waitKey(1)
    #if key == 27:
    #    break

cam.stop_acquisition()
cv2.destroyAllWindows()
