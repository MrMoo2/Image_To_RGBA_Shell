#!venv/bin/python3

import sys
import os
from PIL import Image

#TODO:5 Add parameters (scale*)
#TODO:2 Check the image exists
#TODO:6 Built some more useful output types


# ASCII Constants
#-----------------------------------
ASCII_ESC       =   "\033["
END_ASCII_ESC   =   "m"

CLEAR           =   "0"
SET_BACKGROUND  =   "48"
RGB_SWITCH      =   "2"

NEW_LINE        =   "\n"

PIXEL_CHAR      =   "  "         # NOTE: Use two characters as terminal is elongated
#-----------------------------------


if __name__ == '__main__':

    # Get the arguments
    #-----------------------------------
    input_image=""
    output_type=""
    output_name=""
    width=-1
    height=-1
    scale=-1
    resized=False

    args = sys.argv
    for arg in args[1:]:
        
        # Read in all the secondary parameters
        if input_image == "TRUE":
            input_image = arg
        elif output_type == "TRUE":
            output_type = arg
        elif output_name == "TRUE":
            output_name = arg
        elif width == 0:
            width = int(arg)
        elif height == 0:
            height = int(arg)
        elif scale == 0:
            scale = int(arg)
        
        # Read primary parameters
        if (arg=="-i" or arg=="--input_image"):
            input_image = "TRUE"
        elif (arg=="-t" or arg=="--output_type"):
            output_type = "TRUE"
        elif (arg=="-o" or arg=="--output_name"):
            output_name = "TRUE"
        elif (arg=="-w" or arg=="--width"):
            width = 0
        elif (arg=="-h" or arg=="--height"):
            height = 0
        elif (arg=="-s" or arg=="--scale"):
            scale = 0
        
    # Error handling for parameters
    if input_image=="":
        print("You need to supply an image. -i [IMAGE_NAME] ")
        sys.exit()
    elif (output_type!="show" and output_type!="save"):
        print("You need to supply an output type (show, save). -t [show / save]")
        sys.exit()
    elif (output_type=="save" and output_name==""):
        output_name = "output.dat"
    #-----------------------------------

    
    # Load and resize the image
    #-----------------------------------
    if (width > 0 and height > 0):
        resized=True
        im = Image.open(input_image)
        input_image = "tmp_"+input_image
        newsize = (width,height)
        resized_image = im.resize(newsize, resample=Image.Resampling.BICUBIC)
        resized_image.save(input_image)
    #-----------------------------------


    # Open the resized image
    #-----------------------------------
    im = Image.open(input_image)
    pix = im.load()
    #-----------------------------------


    # Loop through the pixels
    #-----------------------------------
    image_string = ""

    red=0
    green=0
    blue=0

    current_width, current_height = im.size 

    for y in range(0, current_height):
        for x in range(0, current_width):
            # Get the rgb
            red, green, blue, alpha = pix[x,y] # type: ignore
            if alpha==0:
                # The pixel is transparent
                image_string += PIXEL_CHAR
            else:
                # Add the codes and character
                image_string += (ASCII_ESC+SET_BACKGROUND+";"+RGB_SWITCH+";"+str(red)+";"+str(green)+";"+str(blue)+END_ASCII_ESC+PIXEL_CHAR+ASCII_ESC+CLEAR+END_ASCII_ESC)
             
        image_string += NEW_LINE
    #-----------------------------------


    # Do the output stuff
    #-----------------------------------
    if output_type=="show":
        print(image_string)
    elif output_type=="save":
        with open(output_name, 'w') as f:
            f.write(image_string)
    #-----------------------------------

    # Do cleanup
    #-----------------------------------
    if (resized):
        if os.path.exists(input_image):
            os.remove(input_image)
    image_string = ""
    #-----------------------------------

