import imageio.v3 as iio

filenames = ['daisy1.png', 'daisy2.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))
  iio.imwrite('daisy.gif', images, duration = 500, loop = 0)

print("GIF created!")

