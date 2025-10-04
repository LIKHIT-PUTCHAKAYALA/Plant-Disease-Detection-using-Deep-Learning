import tkinter as tk
from picamera import PiCamera
from PIL import Image, ImageTk

class CameraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Camera Feed Application")

        # Create a label to display the camera feed
        self.label = tk.Label(root)
        self.label.pack()

        # Create a button to take camera input
        self.take_input_button = tk.Button(root, text="Take Input", command=self.take_camera_input)
        self.take_input_button.pack()

        # Create a button to exit the application
        self.exit_button = tk.Button(root, text="Exit", command=self.exit_app)
        self.exit_button.pack()

        # Initialize PiCamera
        self.camera = PiCamera()

    def take_camera_input(self):
        # Capture an image from the camera and update the label
        image = self.capture_image()
        photo = ImageTk.PhotoImage(image=Image.fromarray(image))
        self.label.config(image=photo)
        self.label.image = photo

    def capture_image(self):
        # Capture an image from the camera
        image = Image.new('RGB', (640, 480))
        self.camera.capture(image, format='rgb')
        return image

    def exit_app(self):
        # Close the camera and exit the application
        self.camera.close()
        self.root.destroy()

def main():
    # Create a Tkinter window
    root = tk.Tk()

    # Create an instance of the CameraApp class
    app = CameraApp(root)

    # Start the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    main()
