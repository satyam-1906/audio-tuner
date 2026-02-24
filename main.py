import sounddevice as sd
import numpy as np
import queue
import sys
import keyboard
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import time as tim
from scipy.fft import rfft, fftfreq

samplerate = 44100  
channels = 1       
blocksize = 1024   
dtype = 'int16'   

q = queue.Queue()
t = []
amp = []
def callback(indata, frames, time, status):
    """This function is called (from a separate thread) for each audio block."""
    if status:
        print(status, file=sys.stderr)
    q.put(np.array(indata.copy()))
    t.append(tim.time()) 
    amp.append(np.max(indata)) 

def animate(i):
    plt.cla()
    plt.plot(t[-500:], amp[-500:]) 
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.tight_layout()
    freq = fftfreq(blocksize, 1/samplerate) 
    fft_values = rfft(q.get().flatten()) 
    max_freq_index = np.argmax(np.abs(fft_values))
    max_freq = freq[max_freq_index]
    print(f"Current frequency: {max_freq}")



try:
    with sd.InputStream(samplerate=samplerate, channels=channels, blocksize=blocksize, dtype=dtype, callback=callback):
        ani = FuncAnimation(plt.gcf(), animate, interval=500)
        plt.tight_layout()
        plt.show()
        if keyboard.is_pressed('q'):
            print('Exiting program.')
            quit()
        
except Exception as e:
    print(type(e).__name__ + ': ' + str(e))


