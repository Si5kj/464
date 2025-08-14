from PIL import Image


image = Image.open("monro.jpg")
rotated_image = image.rotate(45)
rotated_image.save("rotated.jpg")


print(image.mode) 
cmyk_image = image.convert("CMYK")
cmyk_image.save("1.jpg")
print(cmyk_image.mode) 
print(image.mode) 


print(image.mode) 
cyan, magenta, yellow, wrwfwf = cmyk_image.split()

cyan.save("2.jpg")
magenta.save("3.jpg")
yellow.save("5.jpg")
wrwfwf.save("4.jpg")

image = Image.open("monro.jpg")
image.save("new.jpg")
image.save("another.jpg", format="JPEG")


print(image.mode) 
cyan, magenta, yellow, wrwfwf = cmyk_image.split()  
new_image = Image.merge("CMYK", (cyan, magenta, yellow, wrwfwf ))
new_image.save("6.jpg")


k = (200, 0, cyan.width, cyan.height)
c = cyan.crop(k)

c.save("9.jpg")


k2 = (100, 0, cyan.width-100, cyan.height)
c2 = cyan.crop(k2)

c2.save("11.jpg")


image1 = Image.open("9.jpg")
image2 = Image.open("11.jpg")
image3 = Image.blend(image1, image2, 0.5)

image3.save("10.jpg")



k3 = (0, 0, magenta.width-200, magenta.height)
c3 = magenta.crop(k3)

c3.save("12.jpg")


k4 = (100, 0, magenta.width-100, magenta.height)
c4 = magenta.crop(k4)

c4.save("13.jpg")

image4 = Image.open("12.jpg")
image5 = Image.open("13.jpg")
image6 = Image.blend(image4, image5, 0.5)

image6.save("14.jpg")



k5 = (100, 0, yellow.width-100, yellow.height)
c5 = yellow.crop(k5)

c5.save("15.jpg")


print(image.mode) 
image3, image6, c5 = image.split()  
new_image = Image.merge("CMYK", (image3, image6, c5, wrwfwf))
new_image.save("16.jpg")


print(image)


