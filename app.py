import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import os

from config import MODEL_STYLES
from utils import check_internet
from api import generate_vision_prompt

class PromptGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Image Prompt Generator")
        self.geometry("700x500")
        self.resizable(False, False)
        ctk.set_appearance_mode("Dark") # Default Mode

        # Application Variables
        self.filepath = None
        self.selected_model = ctk.StringVar(value="Midjourney")

        # Application Frames
        self.frame_main = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_progress = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_output = ctk.CTkFrame(self, fg_color="transparent")

        self.setup_main_frame()
        self.setup_progress_frame()
        self.setup_output_frame()

        # Show the Main Frame when App Launch
        self.frame_main.pack(fill="both", expand=True)
    
    # Function to toggle Dark Mode/Light Mode
    def toggle_dark_mode(self):
        current_mode = ctk.get_appearance_mode()
        if current_mode == "Dark":
            ctk.set_appearance_mode("Light")
        else:
            ctk.set_appearance_mode("Dark")

    # --- FRAME 1: MAIN SCREEN ---
    def setup_main_frame(self):
        # Top bar for Dark Mode
        top_bar = ctk.CTkFrame(self.frame_main, fg_color="transparent")
        top_bar.pack(fill="x", padx=20, pady=10)
        self.switch_dark_mode = ctk.CTkSwitch(top_bar, text="Dark Mode", command=self.toggle_dark_mode)
        self.switch_dark_mode.select() # Set to ON by default
        self.switch_dark_mode.pack(side="right")

        # Instructions 
        instructions = """General Instructions:
1. Upload an Image.
2. Select the Image Generation Model.
3. Click Generate Prompt."""
        lbl_intructions = ctk.CTkLabel(self.frame_main, text=instructions, justify="left", font=("Arial", 14))
        lbl_intructions.pack(pady=(20, 40), padx=40, anchor="w")
        
        # Controls
        # Upload Button
        self.btn_upload = ctk.CTkButton(self.frame_main, text="Upload Image", command=self.upload_image, width=200)
        self.btn_upload.pack(pady=10)

        # Filename Label
        self.lbl_filename = ctk.CTkLabel(self.frame_main, text="No File Selected", text_color="grey")
        self.lbl_filename.pack(pady=(0, 20))

        # Dropdown Menu
        self.dropdown_model = ctk.CTkOptionMenu(self.frame_main, variable=self.selected_model, values=list(MODEL_STYLES.keys()), width=200)
        self.dropdown_model.pack(pady=10)

        # Generate Button
        self.btn_generate = ctk.CTkButton(self.frame_main, text="Generate Prompt", command=self.start_generation, width=200, fg_color="#2FA572", hover_color="#107C41")
        self.btn_generate.pack(pady=30)

    # Function to run when an image is uploaded
    def upload_image(self):
        filepath = filedialog.askopenfilename(
            title="Select an Image", 
            filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
        )
        if filepath:
            self.filepath = filepath
            filename = os.path.basename(filepath)
            self.lbl_filename.configure(text=filename, text_color=("black", "white"))

    # --- FRAME 2: PROGRESS SCREEN ---
    def setup_progress_frame(self):
        self.lbl_progress = ctk.CTkLabel(self.frame_progress, text="Generating Prompt...", font=("Arial", 18))
        self.lbl_progress.pack(pady=(150, 20))

        self.progressbar = ctk.CTkProgressBar(self.frame_progress, width=400, mode="indeterminate")
        self.progressbar.pack()

    def start_generation(self):
        # 1. Validation Checks
        if not self.filepath:
            messagebox.showerror("Error", "Please upload an image first.")
            return
        
        valid_extensions = ('.jpg', '.jpeg', '.png')
        if not self.filepath.lower().endswith(valid_extensions):
            messagebox.showerror("Invalid Input", "Uploaded image is not of type png, jpg or jpeg.")
            return
        
        if not check_internet():
            messagebox.showerror("Connection Error", "No Internet Connection detected.")
            return
        
        # 2. Switch Frames and Start Animation
        self.frame_main.pack_forget()
        self.frame_progress.pack(fill="both", expand=True)
        self.progressbar.start()

        # 3. Start API Call in a separate thread to prevent UI Freezing
        threading.Thread(target=self.generate_prompt_api_call, daemon=True).start()

    def generate_prompt_api_call(self):
        try:
            # 1. Fetch description from the API module
            generated_text = generate_vision_prompt(self.filepath)

            # 2. Append the specific model style user selected
            final_prompt = generated_text + MODEL_STYLES[self.selected_model.get()]

            # 3. Switch to output screen safely on the main thread
            self.after(0, self.show_output, final_prompt)

        except Exception as e:
            self.after(0, self.show_error, f"An error occured: {str(e)}")

    def show_error(self, error_msg):
        self.progressbar.stop()
        self.frame_progress.pack_forget()
        self.frame_main.pack(fill="both", expand=True)
        messagebox.showerror("Error", error_msg)

    # --- FRAME 3: OUTPUT SCREEN --- 
    def setup_output_frame(self):
        lbl_title = ctk.CTkLabel(self.frame_output, text="Generated Prompt:", font=("Arial", 18, "bold"))
        lbl_title.pack(pady=(30, 10))

        self.textbox = ctk.CTkTextbox(self.frame_output, width=600, height=250, wrap="word")
        self.textbox.pack(pady=10)

        button_frame = ctk.CTkFrame(self.frame_output, fg_color="transparent")
        button_frame.pack(pady=20)

        # Copy Button
        btn_copy = ctk.CTkButton(button_frame, text="Copy", command=self.copy_to_clipboard, width=150)
        btn_copy.pack(side="left", padx=10)

        # Back Button
        btn_back = ctk.CTkButton(button_frame, text="Back to Main Screen", command=self.back_to_main, width=150, fg_color="gray", hover_color="#555555")
        btn_back.pack(side="left", padx=10)

    def show_output(self, prompt_text):
        self.progressbar.stop()
        self.frame_progress.pack_forget()
        self.frame_output.pack(fill="both", expand=True)

        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        self.textbox.insert("1.0", prompt_text)
        self.textbox.configure(state="disabled") # Make it read-only

    def copy_to_clipboard(self):
        prompt = self.textbox.get("1.0", "end-lc")
        self.clipboard_clear()
        self.clipboard_append(prompt)
        self.update() # Keep clipboard updated
        messagebox.showinfo("Success", "Prompt Copied to Clipboard!")

    def back_to_main(self):
        self.filepath = None
        self.lbl_filename.configure(text="No file selected", text_color="gray")
        self.frame_output.pack_forget()
        self.frame_main.pack(fill="both", expand=True)