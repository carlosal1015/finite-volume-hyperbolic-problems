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


# --- Animation for Figure 0 ---
if ls _plots/frame*fig0.png 1> /dev/null 2>&1; then
    echo "Creating animation for figure 0..."

    # Create GIF
    echo "Creating GIF for figure 0..."
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig0.png -vf "palettegen" palette_fig0.png
    if [ $? -eq 0 ]; then
        ffmpeg -y -framerate 5 -i _plots/frame%04dfig0.png -i palette_fig0.png -filter_complex "paletteuse" solution_animation_fig0.gif
        if [ $? -eq 0 ]; then
            echo "Animation 'solution_animation_fig0.gif' created successfully."
        else
            echo "Error: GIF creation failed for figure 0."
        fi
        rm palette_fig0.png
    else
        echo "Error: ffmpeg palette generation failed for figure 0. Skipping GIF creation."
    fi

    # Create MP4
    echo "Creating MP4 for figure 0..."
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig0.png -c:v libx264 -r 30 -pix_fmt yuv420p -vf "scale=1200:-2" solution_animation_fig0.mp4
    if [ $? -eq 0 ]; then
        echo "Animation 'solution_animation_fig0.mp4' created successfully."
    else
        echo "Error: MP4 creation failed for figure 0."
    fi
else
    echo "No frames found for figure 0. Skipping animation."
fi


# --- Animation for Figure 1 ---
if ls _plots/frame*fig1.png 1> /dev/null 2>&1; then
    echo "Creating animation for figure 1..."

    # Create GIF
    echo "Creating GIF for figure 1..."
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig1.png -vf "palettegen" palette_fig1.png
    if [ $? -eq 0 ]; then
        ffmpeg -y -framerate 5 -i _plots/frame%04dfig1.png -i palette_fig1.png -filter_complex "paletteuse" solution_animation_fig1.gif
        if [ $? -eq 0 ]; then
            echo "Animation 'solution_animation_fig1.gif' created successfully."
        else
            echo "Error: GIF creation failed for figure 1."
        fi
        rm palette_fig1.png
    else
        echo "Error: ffmpeg palette generation failed for figure 1. Skipping GIF creation."
    fi

    # Create MP4
    echo "Creating MP4 for figure 1..."
    ffmpeg -y -framerate 5 -i _plots/frame%04dfig1.png -c:v libx264 -r 30 -pix_fmt yuv420p -vf "scale=1200:-2" solution_animation_fig1.mp4
    if [ $? -eq 0 ]; then
        echo "Animation 'solution_animation_fig1.mp4' created successfully."
    else
        echo "Error: MP4 creation failed for figure 1."
    fi
else
    echo "No frames found for figure 1. Skipping animation."
fi

echo "Done."