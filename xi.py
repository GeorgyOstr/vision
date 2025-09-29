from ximea import xiapi
from timeit import default_timer as dt


#preset
preset_table = {
    500: (1970, 1120, 640),
    750: (1300, 1104, 420),
    1000: (970, 1104, 304),
    1500: (630, 1104, 188),
    2000: (470, 1104, 132)
}

def preset(cam, fps):
    (exp, w, h) = preset_table[fps]
    cam.set_exposure(exp)
    cam.set_param('binning_horizontal', 1)
    cam.set_param('binning_vertical', 2)
    cam.set_param('decimation_horizontal', 2)
    cam.set_param('decimation_vertical', 1)
    cam.set_width(w)
    cam.set_height(h)

cam = xiapi.Camera()
cam.open_device()
cam.set_limit_bandwidth(3040)
cam.set_buffer_policy('XI_BP_UNSAFE')
preset(cam, 1000)
print('Opening first camera...')
print('Exposure was set to %i us' %cam.get_exposure())

img = xiapi.Image()

print('Starting data acquisition...')
cam.start_acquisition()

x = 0
x = dt()
for i in range(1000):
    cam.get_image(img)
    if i%100==0:
         data_raw = img.get_image_data_raw()
         data = list(data_raw)
         print('Image number: ' + str(i))
         print('Image width (pixels):  ' + str(img.width))
         print('Image height (pixels): ' + str(img.height))
         print('First 10 pixels: ' + str(data[:10]))
         print('\n')    
print("fps=", 1000 / (dt() - x))
#stop data acquisition
print('Stopping acquisition...')
cam.stop_acquisition()

#stop communication
cam.close_device()

print('Done.')

