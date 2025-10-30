# Simple Music Player using Python Tkinter and Pygame
# Made easy to understand for beginners :)

# Import required modules
import os
import pygame
from tkinter import *
from tkinter import filedialog, messagebox

# Initialize the music mixer
pygame.mixer.init()

# Create the main window
root = Tk()
root.title("🎶 Simple Music Player")
root.geometry("500x400")
root.config(bg="#202124")  # Dark background

# Variables
current_song = StringVar()
paused = False


# ------------------- FUNCTIONS ------------------- #

def browse_music():
    """Open a folder and show all .mp3 songs inside it"""
    global songs
    folder = filedialog.askdirectory()

    if folder:
        os.chdir(folder)  # Change current working directory
        songs = [file for file in os.listdir(folder) if file.endswith(".mp3")]

        song_list.delete(0, END)  # Clear previous list
        for song in songs:
            song_list.insert(END, song)

        if not songs:
            messagebox.showwarning("No Songs Found", "This folder has no MP3 files.")


def play_music():
    """Play the selected song from the list"""
    global paused
    paused = False

    try:
        song = song_list.get(ACTIVE)
        current_song.set(song)
        pygame.mixer.music.load(song)
        pygame.mixer.music.play()
        status_label.config(text=f"Now Playing: {song}")
    except:
        messagebox.showerror("Error", "Please select a song first!")


def pause_music():
    """Pause the current song"""
    global paused
    if not paused:
        pygame.mixer.music.pause()
        paused = True
        status_label.config(text="Paused ⏸")


def resume_music():
    """Resume the paused song"""
    global paused
    if paused:
        pygame.mixer.music.unpause()
        paused = False
        status_label.config(text=f"Now Playing: {current_song.get()}")


def stop_music():
    """Stop the current song"""
    pygame.mixer.music.stop()
    status_label.config(text="Stopped ⏹")


# ------------------- GUI DESIGN ------------------- #

# Title Label
Label(root, text="🎧 My Music Player", bg="#202124", fg="#1DB954",
      font=("Helvetica", 18, "bold")).pack(pady=10)

# Song List Box
frame = Frame(root, bg="#202124")
frame.pack(pady=10)

scroll = Scrollbar(frame)
scroll.pack(side=RIGHT, fill=Y)

song_list = Listbox(frame, width=60, height=10, bg="#EEEEEE", fg="#202124",
                    font=("Arial", 10), yscrollcommand=scroll.set)
song_list.pack(padx=10, pady=10)

scroll.config(command=song_list.yview)

# Control Buttons
control_frame = Frame(root, bg="#202124")
control_frame.pack(pady=20)

Button(control_frame, text="▶ Play", command=play_music, width=10,
       bg="#1DB954", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5)

Button(control_frame, text="⏸ Pause", command=pause_music, width=10,
       bg="#1DB954", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5)

Button(control_frame, text="⏵ Resume", command=resume_music, width=10,
       bg="#1DB954", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5)

Button(control_frame, text="⏹ Stop", command=stop_music, width=10,
       bg="#1DB954", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=3, padx=5)

# Browse Button
Button(root, text="📁 Browse Folder", command=browse_music, bg="#333333", fg="white",
       font=("Arial", 10, "bold")).pack(pady=10)

# Status Label
status_label = Label(root, text="Welcome! Load a folder to start 🎵",
                     bg="#202124", fg="white", font=("Arial", 10))
status_label.pack(pady=10)

# Run the window loop
root.mainloop()
