# MonerCanva

A beautiful, modern text-to-image generator powered by Stable Diffusion XL 1024, built with Gradio.

## Features

- **Text-to-Image Generation**: Create stunning images from text descriptions
- **Multiple Resolutions**: Support for 9 different aspect ratios
- **Batch Generation**: Generate up to 4 samples at once
- **Modern UI**: Clean, dark-themed interface with gradient accents
- **Auto-Download**: Automatically saves generated images to temporary directory

## Supported Resolutions

- 1024x1024 (Square)
- 1152x896
- 1216x832
- 1344x768
- 1536x640 (Ultra-wide)
- 640x1536 (Portrait)
- 768x1344
- 832x1216
- 896x1152

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone or download this repository

2. Install required dependencies:
   ```bash
   pip install gradio requests pillow
   ```

3. Set up your Stability AI API key:
   - Get your API key from [Stability AI](https://platform.stability.ai/)
   - Replace the hardcoded API key in `app.py` line 22 with your own key, or set it as an environment variable:
     ```bash
     set STABILITY_API_KEY=your-api-key-here
     ```

## Usage

1. Run the application:
   ```bash
   python app.py
   ```

2. Open your browser and navigate to:
   ```
   http://127.0.0.1:7860
   ```

3. Enter your prompt (e.g., "A serene mountain lake at sunrise, cinematic")

4. Select your desired resolution and number of samples

5. Click "Generate" and wait for your image

6. Download the generated image using the download link

## Project Structure

```
AI PROJ/
├── app.py       # Main application file
├── README.md    # This file
├── demo.py      # (Additional files)
└── de.py        # (Additional files)
```

## Configuration

The application runs on:
- **Host**: 127.0.0.1 (localhost)
- **Port**: 7860
- **Share**: Disabled (local only)

To enable public sharing, modify the launch settings in `app.py`:
```python
demo.launch(server_name="0.0.0.0", server_port=7860, share=True)
```

## Technical Details

- **API**: Stability AI v1 Generation API
- **Model**: stable-diffusion-xl-1024-v1-0
- **Framework**: Gradio
- **Image Processing**: Pillow (PIL)
- **Timeout**: 120 seconds per request

## Security Note

⚠️ **Important**: The current code contains a hardcoded API key. For production use:
- Remove the hardcoded key from the code
- Use environment variables instead
- Never commit API keys to version control

## Troubleshooting

### Common Issues

**"Missing API key" error**
- Ensure you've set the `STABILITY_API_KEY` environment variable or replaced the hardcoded key

**"Invalid resolution" error**
- Check that you're using one of the supported resolutions listed above

**Network timeout**
- Large images may take longer to generate
- Check your internet connection
- Verify your API key is valid and has credits

**Module not found**
- Run `pip install gradio requests pillow` to install all dependencies

## License

This project is for educational and personal use.

## Credits

- Built with [Gradio](https://gradio.app/)
- Powered by [Stability AI](https://stability.ai/)
- Uses Stable Diffusion XL 1024

---

**MonerCanva** • Generate beautiful images from text
