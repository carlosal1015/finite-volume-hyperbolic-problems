import numpy as np
import matplotlib.pyplot as plt
import os
import glob
import re
import subprocess
import shutil

# Create a directory to store the animation frames
output_dir = 'animation_frames'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

def read_fort_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    return lines

def parse_fort_q_2d(lines, meqn):
    grid_number = int(lines[0].split()[0])
    amr_level = int(lines[1].split()[0])
    mx = int(lines[2].split()[0])
    my = int(lines[3].split()[0])
    xlow = float(lines[4].split()[0])
    ylow = float(lines[5].split()[0])
    dx = float(lines[6].split()[0])
    dy = float(lines[7].split()[0])

    q_data_flat = []
    # Data starts from line 9 (index 8, but there is a blank line at 9)
    for line in lines[9:]:
        values = [float(val) for val in line.strip().split() if val]
        q_data_flat.extend(values)
    
    q = np.array(q_data_flat)
    
    num_vals = meqn * mx * my
    if q.size < num_vals:
        q = np.pad(q, (0, num_vals - q.size), 'constant')

    q = q[:num_vals]
    # The data is ordered as (i,j,m) where i is x, j is y, m is component
    # It is read from a flat file, where the fortran write would be like
    # do j=1,my
    #  do i=1,mx
    #   write(..) q(1:meqn,i,j)
    #  enddo
    # enddo
    # which means the mx index varies fastest. Python's default reshape is C-order (row-major)
    # but the data is written component by component for each cell, then cell by cell varying x then y.
    # So we have (p11, u11, v11, p21, u21, v21, ...).
    # We can reshape to (my, mx, meqn) and then transpose.
    q = q.reshape(my, mx, meqn)
    q = q.transpose(2, 1, 0) # new shape: (meqn, mx, my)
    
    return mx, my, xlow, ylow, dx, dy, q

def parse_fort_t(lines):
    time = float(lines[0].split()[0])
    return time

# --- Main script ---
MEQN = 3 # Number of equations for 2D acoustics (p, u, v)

fort_dir = '.'
if os.path.isdir('_output'):
    print("Found '_output' directory, using data from there.")
    fort_dir = '_output'

q_files = sorted(glob.glob(os.path.join(fort_dir, 'fort.q*')))

if not q_files:
    print("Error: No 'fort.q*' files found.")
    exit()

print(f"Found {len(q_files)} 'fort.q' files.")

for q_filename in q_files:
    # Extract the number from the filename
    match = re.search(r'(\d+)$', q_filename)
    if not match:
        continue
    
    frame_num = int(match.group(1))
    
    # Corresponding t file
    t_filename = os.path.join(fort_dir,f'fort.t{frame_num:04d}')

    if not os.path.exists(t_filename):
        print(f"Warning: Corresponding time file '{t_filename}' not found. Skipping frame {frame_num}.")
        continue
    
    q_lines = read_fort_file(q_filename)
    t_lines = read_fort_file(t_filename)
    
    mx, my, xlow, ylow, dx, dy, q = parse_fort_q_2d(q_lines, MEQN)
    time = parse_fort_t(t_lines)
    
    x = np.linspace(xlow + dx/2, xlow + (mx - 0.5) * dx, mx)
    y = np.linspace(ylow + dy/2, ylow + (my - 0.5) * dy, my)
    X, Y = np.meshgrid(x, y)

    # Plotting
    fig, axes = plt.subplots(MEQN, 1, figsize=(8, 12), sharex=True, sharey=True)
    fig.suptitle(f'Time t = {time:.8f}', fontsize=16)
    
    # Plot for q[0] (pressure)
    im = axes[0].pcolormesh(X, Y, q[0,:,:].T, shading='auto')
    axes[0].set_title('Pressure (q[0])')
    axes[0].set_ylabel('y')
    axes[0].set_aspect('equal')
    fig.colorbar(im, ax=axes[0])

    # Plot for q[1] (u-velocity)
    im = axes[1].pcolormesh(X, Y, q[1,:,:].T, shading='auto')
    axes[1].set_title('u-velocity (q[1])')
    axes[1].set_ylabel('y')
    axes[1].set_aspect('equal')
    fig.colorbar(im, ax=axes[1])

    # Plot for q[2] (v-velocity)
    im = axes[2].pcolormesh(X, Y, q[2,:,:].T, shading='auto')
    axes[2].set_title('v-velocity (q[2])')
    axes[2].set_xlabel('x')
    axes[2].set_ylabel('y')
    axes[2].set_aspect('equal')
    fig.colorbar(im, ax=axes[2])

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    
    # Save the plot
    plot_filename = os.path.join(output_dir, f'solution_{frame_num:04d}.png')
    plt.savefig(plot_filename)
    plt.close(fig) # Close the figure to free up memory
    
    print(f"Generated frame: {plot_filename}")

print("\nAll frames generated successfully.")


# --- Create animations ---
print("\nCreating animations...")
gif_ok = False
mp4_ok = False
output_name = 'solution_animation_combined'

# --- GIF Animation ---
try:
    print("Creating GIF animation...")
    palette_cmd = [
        'ffmpeg', '-y',
        '-framerate', '5',
        '-i', os.path.join(output_dir, 'solution_%04d.png'),
        '-vf', 'palettegen',
        'palette.png'
    ]
    subprocess.run(palette_cmd, check=True)

    gif_cmd = [
        'ffmpeg', '-y',
        '-framerate', '5',
        '-i', os.path.join(output_dir, 'solution_%04d.png'),
        '-i', 'palette.png',
        '-filter_complex', 'paletteuse',
        f'{output_name}.gif'
    ]
    subprocess.run(gif_cmd, check=True)
    os.remove('palette.png')
    print(f"Successfully created '{output_name}.gif'")
    gif_ok = True
except (subprocess.CalledProcessError, FileNotFoundError) as e:
    print("Error creating GIF animation.")
    if isinstance(e, subprocess.CalledProcessError):
        print(f"ffmpeg command failed with exit code {e.returncode}")


# --- MP4 Animation ---
try:
    print("\nCreating MP4 animation...")
    mp4_cmd = [
        'ffmpeg', '-y',
        '-framerate', '5',
        '-i', os.path.join(output_dir, 'solution_%04d.png'),
        '-vf', 'scale=1200:-2',
        '-c:v', 'libx264',
        '-r', '30',
        '-pix_fmt', 'yuv420p',
        f'{output_name}.mp4'
    ]
    subprocess.run(mp4_cmd, check=True)
    print(f"Successfully created '{output_name}.mp4'")
    mp4_ok = True
except (subprocess.CalledProcessError, FileNotFoundError) as e:
    print("Error creating MP4 animation.")
    if isinstance(e, subprocess.CalledProcessError):
        print(f"ffmpeg command failed with exit code {e.returncode}")

# --- Cleanup frames ---
if gif_ok and mp4_ok:
    print("\nCleaning up temporary frames...")
    shutil.rmtree(output_dir)
else:
    print("\nOne or more animations failed to create. Not cleaning up frames.")

print("\nDone.")