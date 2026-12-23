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

def parse_fort_q(lines, meqn):
    grid_number = int(lines[0].split()[0])
    amr_level = int(lines[1].split()[0])
    mx = int(lines[2].split()[0])
    xlow = float(lines[3].split()[0])
    dx = float(lines[4].split()[0])

    q_data_flat = []
    # Data starts from line 5
    for line in lines[5:]:
        values = [float(val) for val in line.strip().split() if val]
        q_data_flat.extend(values)
    
    q = np.array(q_data_flat)
    
    num_vals = meqn * mx
    if q.size < num_vals:
        # Not enough data, pad with zeros
        q = np.pad(q, (0, num_vals - q.size), 'constant')

    q = q[:num_vals]
    q = q.reshape(mx, meqn).T
    
    return mx, xlow, dx, q

def parse_fort_t(lines):
    time = float(lines[0].split()[0])
    return time

# --- Main script ---
MEQN = 2 # Number of equations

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
    
    mx, xlow, dx, q = parse_fort_q(q_lines, MEQN)
    time = parse_fort_t(t_lines)
    
    x = np.linspace(xlow + dx/2, xlow + (mx - 0.5) * dx, mx)
    
    # Plotting
    fig, axes = plt.subplots(MEQN, 1, figsize=(10, 8), sharex=True)
    
    # Plot for q[0]
    axes[0].plot(x, q[0,:], '-o', markersize=2, color='blue')
    axes[0].set_title(f'q[0] at time t = {time:.8f}')
    axes[0].set_ylabel('q[0]')
    axes[0].grid(True)
    axes[0].set_ylim(-0.5, 1)

    # Plot for q[1]
    axes[1].plot(x, q[1,:], '-o', markersize=2, color='blue')
    axes[1].set_title(f'q[1] at time t = {time:.8f}')
    axes[1].set_xlabel('x')
    axes[1].set_ylabel('q[1]')
    axes[1].grid(True)
    axes[1].set_ylim(-0.5, 0.5)

    plt.tight_layout()
    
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
    subprocess.run(palette_cmd, check=True, capture_output=True, text=True)

    gif_cmd = [
        'ffmpeg', '-y',
        '-framerate', '5',
        '-i', os.path.join(output_dir, 'solution_%04d.png'),
        '-i', 'palette.png',
        '-filter_complex', 'paletteuse',
        f'{output_name}.gif'
    ]
    subprocess.run(gif_cmd, check=True, capture_output=True, text=True)
    os.remove('palette.png')
    print(f"Successfully created '{output_name}.gif'")
    gif_ok = True
except (subprocess.CalledProcessError, FileNotFoundError) as e:
    print("Error creating GIF animation.")
    if isinstance(e, subprocess.CalledProcessError):
        print("FFMPEG stdout:", e.stdout)
        print("FFMPEG stderr:", e.stderr)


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
    subprocess.run(mp4_cmd, check=True, capture_output=True, text=True)
    print(f"Successfully created '{output_name}.mp4'")
    mp4_ok = True
except (subprocess.CalledProcessError, FileNotFoundError) as e:
    print("Error creating MP4 animation.")
    if isinstance(e, subprocess.CalledProcessError):
        print("FFMPEG stdout:", e.stdout)
        print("FFMPEG stderr:", e.stderr)

# --- Cleanup frames ---
if gif_ok and mp4_ok:
    print("\nCleaning up temporary frames...")
    shutil.rmtree(output_dir)
else:
    print("\nOne or more animations failed to create. Not cleaning up frames.")

print("\nDone.")
