#!/bin/bash

# This script generates animations from the png files in the _plots directory.
# It assumes that the plot frames have already been generated
# (e.g., by running `make .plots`).

# Check if _plots directory exists
if [ ! -d "_plots" ]; then
    echo "Error: Directory _plots not found."
    echo "Please generate plots first (e.g., by running 'make .plots')."
    exit 1
fi


# --- Animation for Figure 1 ---
if ls _plots/frame*fig1.png 1> /dev/null 2>&1; then
    echo "Creating animation for figure 1..."

    # Step 1: Create palette
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig1.png -vf "palettegen" palette_fig1.png
     if [ $? -ne 0 ]; then
        echo "Error: ffmpeg palette generation failed for figure 1."
        exit 1
    fi

    # Step 2: Create GIF
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig1.png -i palette_fig1.png -filter_complex "paletteuse" solution_animation_fig1.gif
    if [ $? -ne 0 ]; then
        echo "Error: Animation creation failed for figure 1."
        rm -f palette_fig1.png # clean up
        exit 1
    fi

    # Step 3: Cleanup
    rm palette_fig1.png

    echo "Animation 'solution_animation_fig1.gif' created successfully."
else
    echo "No frames found for figure 1. Skipping animation."
fi

echo "Done."
