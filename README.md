<table width="100%">
  <tr>
    <td align="Left">
      <h1>Image to Prompt Generator</span></h1>
      <h3 style="margin-top: -10px;">Open-Source, Made with Custom Tkinter</h3>
    </td>
  </tr>
</table>

## ℹ️ Introduction 
Image to Prompt Generator is an open-source desktop application that converts images into detailed AI prompts using Google's Gemini API.

Simply upload an image, select your preferred image generation model, and the application generates a descriptive prompt that can be used with AI image generators such as Stable Diffusion, Midjourney, DALL-E, and more!

## 🖼️ Screenshots
<div align="center">
<img src="img/1.png" alt="GUI" width="550" /><br>
<p><em>Fig. 1 Img to Prompt Generator (Dark Mode)</em></p>
<img src="img/2.png" alt="GUI" width="550" /><br>
<p><em>Fig. 2 Img to Prompt Generator (Light Mode)</em></p>
</div>

## 🛠️ Technologies Used
- **Python**: Efficient coding
- **Custom Tkinter**: Python Framework for GUI Applications
- **Google Gemini API**: To describe and generate the prompt

## ✨ Features

- Upload any image
- Analyze image using Google Gemini
- Generate detailed AI image prompts
- Supports multiple image generation models
- Light and Dark mode support
- Simple and user-friendly interface

## 🧰 Installation and Usage
### Prerequisites
Make sure you have python 3.10 or later installed.

1. Download and Extract the archive file from the releases section.
2. Get your Google Gemini API Key from Google AI Studio.
3. Open the `config.py` file and paste your Google Gemini API Key in Line 1: 
```bash
GEMINI_API_KEY = "Enter your Gemini API Key"
```
4. Enter the name of the latest image generation model in Line 2: 
```bash
MODEL_NAME = "Name-of-the-model"
```
5. Run the `main.py` file: 
```bash 
python 3 main.py
```
6. Click on the 'Upload Image' button and select your desired image.
7. Select the Image Generation Model of your choice from the drop down menu.
8. Click on the 'Generate Prompt' button to start the generation.
9. The generated prompt will be displayed on the screen.

## 🤝 Contributing
Contributions are welcome! Make this tool even better by putting your expertise into it. 

## 🙏 Acknowledgements

- Google Gemini API
- CustomTkinter
- Python Community

### ❤️ Thank you for using/showing interest in this tool 😊