"""The trail data structure is subjected to a simple diffusion operator after every
system step (a system step is defined as a sensory sampling of the environment and attempted forward
movement for every member of the population). The diffusion operator takes the form of a pseudo-
parallel simple mean filter in a 3 × 3 kernel that is subject to an adjustable decay value to affect chemo-
attractant persistence"""
import numpy as np
import cv2

class TrailMap:
    def __init__(self, size):
        self.grid = np.zeros((size, size))

    def diffuse(self, kernel_size):
        self.grid = cv2.GaussianBlur(self.grid,(kernel_size,kernel_size),0)
        return 
    
    def decay(self, decayT):
        self.grid *= decayT