#### Convert an image into RGBA for output (image_to_rgba.py) 1.0

Primarily built to output image into shell codes. Uses "pillow" (Python Imaging Library) (https://pypi.org/project/pillow/).

##### Basic Usage

```
./image_to_rgba.py -i test.png -t show
```

Options are...

```
    -i, --input_image       Input image path and name.
    -t, --output_type       Two options show or save.

    -o, --output_name       If using save, give the file a name.

    -w, --width             Change the width, creates a temparary copy to process.
    -h, --height            Change the height, creates a temparary copy to process.

    -s, --scale             TODO:3 Not built yet.

```

##### TODO
    5 Add parameters (scale*)
    2 Check the image exists
    6 Built some more useful output types

Feel free to do with this as you please, but I take no responsibility for its use or functionality. That said...

Any bugs or pointers... <script@rubbermonkeys.co.uk>.
